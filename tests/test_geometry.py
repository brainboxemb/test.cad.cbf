"""Prove the independent STEP validator distinguishes equal-volume wrong locations."""

from pathlib import Path

import pytest

from OCP.BRepAlgoAPI import BRepAlgoAPI_Cut
from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox
from OCP.gp import gp_Pnt
from OCP.IFSelect import IFSelect_RetDone
from OCP.STEPControl import STEPControl_AsIs, STEPControl_Writer

from qualification.geometry import inspect


def make_pocket(path: Path, center: float) -> None:
    """Write a known box with one pocket, without using CBF or its CAD programs."""
    stock = BRepPrimAPI_MakeBox(gp_Pnt(-10,-10,-2),20,20,4).Shape()
    tool = BRepPrimAPI_MakeBox(gp_Pnt(center-1,-1,0),2,2,4).Shape()
    cut = BRepAlgoAPI_Cut(stock,tool)
    assert cut.IsDone()
    writer = STEPControl_Writer()
    assert writer.Transfer(cut.Shape(),STEPControl_AsIs) == IFSelect_RetDone
    assert writer.Write(str(path)) == IFSelect_RetDone


def test_equal_volume_is_not_equal_geometry(tmp_path):
    """The same amount of material removed from the wrong pocket must be detected."""
    correct = tmp_path / "correct.step"
    wrong = tmp_path / "wrong.step"
    make_pocket(correct,-3)
    make_pocket(wrong,3)
    probes = (((-3,0,1),False),((3,0,1),True),((-3,0,-1),True),((30,0,0),False))
    expected = inspect(correct,probes)
    actual = inspect(wrong,probes)
    assert expected["step_volume"] == pytest.approx(1592)
    assert actual["step_volume"] == pytest.approx(expected["step_volume"])
    assert all(p["actual"] == p["expected"] for p in expected["points"])
    assert [p["point"] for p in actual["points"] if p["actual"] != p["expected"]] == [
        (-3,0,1),(3,0,1),
    ]


def test_boundary_is_not_interior(tmp_path):
    """A point on the skin is inconclusive, not a passing material probe."""
    path = tmp_path / "box.step"
    make_pocket(path,-3)
    result = inspect(path,(((10,0,0),True),))
    assert result["points"][0]["actual"] is None
