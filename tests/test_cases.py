"""The scenario index and the Python case definitions must agree."""

import ast
from pathlib import Path

from behave.parser import parse_file

from cases import FAMILIES, all_cases
from verification.report import generate


def test_every_case_has_one_behave_scenario():
    """Every checked-in model has exactly one documented Behave scenario.

    ---
    given: all feature files and independent case definitions.
    expect: identical case IDs, no duplicates, and a description for every outline.
    """
    ids = []
    for path in Path("features").glob("*.feature"):
        text = path.read_text(encoding="utf-8")
        assert "# description:" in text and "# rules:" in text, path
        feature = parse_file(str(path))
        for scenario in feature.scenarios:
            for examples in scenario.examples:
                ids.extend(row["case"] for row in examples.table.rows)
    expected = [case.id for case in all_cases()]
    assert len(ids) == len(set(ids)), "Duplicate Behave scenario IDs"
    missing = sorted(set(expected)-set(ids))
    unknown = sorted(set(ids)-set(expected))
    assert not missing and not unknown, f"Missing scenarios: {missing}; unknown IDs: {unknown}"


def test_models_are_valid_python_and_expectations_are_complete():
    """All models are ordinary files, with independent verification data.

    ---
    given: the registered cases and their model files.
    expect: each model exists, parses, and has the required geometric expectations.
    """
    cases = all_cases()
    assert {case.model_path for case in cases} == set(Path("cases").resolve().glob("*/*/model.py"))
    for case in cases:
        ast.parse(case.model_path.read_text(encoding="utf-8"))
        if case.error:
            assert case.volume is None
        else:
            assert case.volume > 0 and case.bounds and case.probes
            assert len({point for point, _ in case.probes}) == len(case.probes)


def test_report_marks_missing_results(tmp_path):
    generate(tmp_path / "results", tmp_path / "output", "test", "")
    report = (tmp_path / "output" / "README.md").read_text()
    assert f"| solidcraft | 0 | 0 | 0 | 0 | 0 | {len(all_cases())} |" in report
    assert (tmp_path / "output" / "index.html").is_file()


def test_report_lists_wrong_geometry(tmp_path):
    """A failure must be easy to find from the top-level output page."""
    import json

    case = all_cases()[0]
    folder = tmp_path / "results" / "solidcraft" / case.id
    folder.mkdir(parents=True)
    (folder / "result.json").write_text(json.dumps({
        "status": "failed", "problem": "wrong material", "points": [],
    }))
    generate(tmp_path / "results", tmp_path / "output", "test", "")
    page = (tmp_path / "output" / "failures.md").read_text()
    assert f"[{case.id}]({case.id}/README.md)" in page
    assert "FAIL" in page


def test_verifiers_do_not_build_models():
    """Verification must not call CBF or construct Python model source.

    ---
    given: all independent verification modules.
    expect: no CBF imports, code generation or execution of the model file.
    """
    for family in FAMILIES:
        path = Path(family.__file__)
        tree = ast.parse(path.read_text(encoding="utf-8"))
        assert ast.get_docstring(tree) and "rules:" in ast.get_docstring(tree), path
        for node in ast.walk(tree):
            if isinstance(node, ast.ImportFrom):
                assert not (node.module or "").startswith("cbf"), path
            elif isinstance(node, ast.Import):
                assert all(not alias.name.startswith("cbf") for alias in node.names), path
            elif isinstance(node, ast.Constant) and isinstance(node.value, str):
                assert "from cbf import" not in node.value, path



def test_design_index_covers_all_cases_once():
    """Group variants without removing any verification scenario."""
    from cases.hierarchy import hierarchy

    categories = hierarchy(all_cases())
    assert len(categories) == 3
    families = {f["id"]: f for c in categories for f in c["families"]}
    pockets = families["clipped_faces"]["models"]
    assert len(pockets) == 1 and len(pockets[0]["cases"]) == 16
    assert len(families["composite_models"]["models"]) == 11
    assert sum(len(m["cases"]) for f in families.values() for m in f["models"]) == len(all_cases())


def test_seam_support_upper_wall_and_manifold_step():
    """The foot bevel is local and counterbore probes are not on the step face."""
    from cases.composite_models.verify import manifold, straight_coupler

    for wall in (3, 5, 7):
        _, _, points = straight_coupler(wall)
        probes = dict(points)
        assert probes[(wall/2, -47, 19.5+1.5*4.25)] is True
        assert probes[(wall/2, 47, 19.5+1.5*4.25)] is True
        assert probes[(-17.8, 0, 0.2)] is False
    _, _, points = manifold()
    probes = dict(points)
    assert probes[(-30, 15, 9.5)] is True
    assert probes[(-30, 15, 10.5)] is False


def test_corner_bracket_preserves_catalog_volumes():
    """Verify unchanged historical values and the original analytic seat formula."""
    import math
    from cases.corner_bracket.verify import NOMINAL, VOLUMES, expectations, seat_volume

    assert VOLUMES == {
        "fillet": 35136.38448349045,
        "sharp": 35053.328422281185,
        "chamfer": 35246.196661245405,
    }
    for variant, volume in VOLUMES.items():
        expected, bounds, points = expectations(NOMINAL, variant)
        assert math.isclose(expected, volume, rel_tol=0, abs_tol=1e-8)
        assert bounds == ((-12, -12, -60), (60, 12, 12))
        assert len(points) > 60
    profile = expectations(NOMINAL, stage="profile")[0]
    seats = expectations(NOMINAL, stage="seats")[0]
    assert math.isclose(profile - seats, seat_volume(NOMINAL), abs_tol=1e-8)


def test_catalog_edit_sequences_match_original_contract():
    """Check all 41 original edits, and the original final volume checkpoints."""
    from cases.corner_bracket.verify import parameter_sequence

    final = {"sharp":39601.56626290626, "fillet":39741.86092597416,
             "chamfer":39927.64538498802}
    diameters = {"sharp":34804.48286819033, "fillet":34887.53892939960,
                 "chamfer":34997.35110715455}
    total = 0
    for variant in final:
        changes = list(parameter_sequence(variant))
        direct = list(parameter_sequence(variant,direct=True))
        total += len(changes)+len(direct)
        assert abs(changes[-1].volume-final[variant]) < 1e-8
        assert abs(direct[-1].volume-diameters[variant]) < 1e-8
        assert changes[-1].bounds == ((-12,-13,-63),(62,13,12))
    assert total == 41


def test_consistent_test_terminology():
    """Keep the test suite's own wording consistent in source, docs and CI."""
    import re
    from subprocess import check_output

    root = Path(__file__).resolve().parents[1]
    forbidden = re.compile(r"qual" + r"if(?:ication|ying|ied|y|ies)", re.IGNORECASE)
    paths = check_output(["git", "ls-files", "-z"], cwd=root).decode().split("\0")
    violations = []
    for name in filter(None, paths):
        path = root / name
        if forbidden.search(name):
            violations.append(name)
        if path.suffix not in {".md", ".py", ".json", ".yml", ".yaml", ".feature", ".txt"}:
            continue
        # Do not rewrite links into other repositories or historical evidence.
        content = re.sub(r"https?://[^\s)\]<>]+", "", path.read_text(encoding="utf-8"))
        if forbidden.search(content):
            violations.append(name)
    assert not violations, sorted(set(violations))


def test_original_acrylic_assembly_targets():
    """Retain the original five/five/seven solid and six/four/seven edit contracts."""
    cases = {case.id:case for case in all_cases()}
    for name,count,edits in (("top",5,6),("side",5,4),("vertical",7,7)):
        case = cases[f"acrylic_letter/{name}-assembly"]
        assert case.solids == len(case.parts) == count
        assert len(case.edits) == edits
        for state in (case,*case.edits):
            assert state.solids == len(state.parts) == count
            assert abs(sum(part.volume for part in state.parts)-state.volume) < 1e-8
        reopened = cases[case.id+"-reopen"]
        assert reopened.model_path == case.model_path
        assert reopened.edits == case.edits[:1]
