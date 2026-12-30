"""Verify the comparison algorithm without either CAD backend."""

from pathlib import Path

import pytest

from cases import all_cases
from qualification.equivalence import compare, definitions, evaluate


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
            case = cases[endpoint["case"]]
            assert case.solids == 1
            assert endpoint["file"] in {"model.step", *(
                f"edit-{index:02}.step" for index in range(1, len(case.edits)+1)
            )}


def test_missing_exports_are_blocked(tmp_path):
    """An absent export is neither an equal shape nor a skipped success."""
    results = evaluate(tmp_path)
    assert len(results) == 22
    assert all(row["status"] == "blocked" for row in results)
