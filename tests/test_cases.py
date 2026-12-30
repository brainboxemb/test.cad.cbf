"""The scenario index and the Python case definitions must agree."""

import ast
from pathlib import Path

from behave.parser import parse_file

from cases import all_cases
from qualification.report import generate


def test_every_case_has_one_behave_scenario():
    ids = []
    for path in Path("features").glob("*.feature"):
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
    for case in all_cases():
        ast.parse(case.source)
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
