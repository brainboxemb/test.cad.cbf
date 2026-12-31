"""Verify the comparison algorithm without either CAD backend."""

from pathlib import Path

import pytest

from cases import all_cases
from verification.equivalence import compare, definitions, evaluate


def write_box(path: Path, x: float):
    """Export a synthetic 10 mm cube at a chosen location."""
    from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox
    from OCP.gp import gp_Pnt
    from OCP.IFSelect import IFSelect_RetDone
    from OCP.STEPControl import STEPControl_AsIs, STEPControl_Writer

    shape = BRepPrimAPI_MakeBox(gp_Pnt(x, 0, 0), 10, 10, 10).Shape()
    writer = STEPControl_Writer()
    assert writer.Transfer(shape, STEPControl_AsIs) == IFSelect_RetDone
    assert writer.Write(str(path)) == IFSelect_RetDone


def test_equal_volume_is_not_equal_geometry(tmp_path):
    """A half-millimeter shift changes 50 mm³ on each side, despite equal volumes."""
    left, right = tmp_path / "left.step", tmp_path / "right.step"
    write_box(left, 0)
    write_box(right, 0.5)
    result = compare(left, right)
    assert result["status"] == "different"
    assert result["left_only_mm3"] == pytest.approx(50)
    assert result["right_only_mm3"] == pytest.approx(50)
    assert result["difference_mm3"] == pytest.approx(100)
    write_box(right, 0)
    assert compare(left, right)["status"] == "equal"


def test_pairs_reference_existing_exports():
    """Every comparison identifies a real model or its declared edit state."""
    cases = {case.id: case for case in all_cases()}
    pairs = definitions()
    assert len({pair["id"] for pair in pairs}) == len(pairs)
    for pair in pairs:
        assert pair["scope"] in {"each_backend", "cross_backend"}
        for side in ("left", "right"):
            endpoint = pair[side]
            if "reference" in endpoint:
                assert Path(endpoint["reference"]).is_file()
                assert endpoint["source"].startswith("https://")
                continue
            case = cases[endpoint["case"]]
            assert case.solids == 1
            assert endpoint["file"] in {"model.step", *(
                f"edit-{index:02}.step" for index in range(1, len(case.edits)+1)
            )}


def test_missing_exports_are_blocked(tmp_path):
    """An absent export is neither an equal shape nor a skipped success."""
    results = evaluate(tmp_path)
    expected = {
        (pair["id"], left, right)
        for pair in definitions()
        for left, right in (
            (("solidcraft", "mitcad"),) if pair["scope"] == "cross_backend"
            else (("solidcraft", "solidcraft"), ("mitcad", "mitcad"))
        )
        # A retained STEP reference replaces the endpoint's backend name.
        for left, right in ((
            "reference" if "reference" in pair["left"] else left,
            "reference" if "reference" in pair["right"] else right,
        ),)
    }
    actual = [
        (row["id"], row["left"]["backend"], row["right"]["backend"])
        for row in results
    ]
    assert len(actual) == len(expected)
    assert set(actual) == expected
    assert all(row["status"] == "blocked" for row in results)


def test_catalog_reference_is_unchanged():
    """The original 2026 production STEP must retain its exact Git blob identity."""
    import hashlib

    from verification.equivalence import compare

    path = Path("cases/corner_bracket/reference/production-reference.step")
    data = path.read_bytes()
    blob = hashlib.sha1(f"blob {len(data)}\0".encode()+data).hexdigest()
    assert blob == "cb81b2c38c4b41e1f157286b97285809602c8407"
    result = compare(path, path, 0.05)
    assert result["status"] == "equal"
    assert result["tolerance_mm3"] == 0.05


def test_original_bench_dog_reference_is_unchanged():
    """Preserve the exact catalog reference blob, not a CBF export."""
    import hashlib
    data = Path("cases/flex_bench_dog/reference/regular-logo-reference.step").read_bytes()
    assert hashlib.sha1(f"blob {len(data)}\0".encode()+data).hexdigest() == "0b334add2ff25a4fab778487885b8f5c8bbaecf1"

def test_documented_reference_translation(tmp_path):
    """An explicit historical datum shift is applied, not guessed from bounds."""
    left, right = tmp_path / "left.step", tmp_path / "right.step"
    write_box(left, 0)
    write_box(right, -4)
    assert compare(left, right)["status"] == "different"
    result = compare(left, right, right_translation=(4, 0, 0))
    assert result["status"] == "equal"
    assert result["difference_mm3"] == pytest.approx(0)
