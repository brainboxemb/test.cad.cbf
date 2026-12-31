"""Exercise assembly checks using synthetic solids, without starting CAD."""

from itertools import permutations
from types import SimpleNamespace

import pytest

from cases.spec import Part
from verification.assembly import measure_parts, overlaps, part_errors, assembly_errors


def test_individual_placement_matches_once():
    """Equal total volume cannot hide a missing or displaced component."""
    expected = (Part("left",8,((0,0,0),(2,2,2))),
                Part("right",8,((4,0,0),(6,2,2))))
    actual = [{"volume":p.volume,"bounds":p.bounds} for p in expected]
    for order in permutations(actual):
        assert not part_errors(expected,order,0.05,"STEP")
    assert part_errors(expected,[actual[0],actual[0]],0.05,"STEP")


def test_interference_is_measured_not_inferred():
    """Two overlapping boxes share 4 mm³; a touching third box shares none."""
    from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox
    from OCP.gp import gp_Pnt

    solids = [BRepPrimAPI_MakeBox(gp_Pnt(x,0,0),2,2,2).Shape()
              for x in (0,1,3)]
    rows = measure_parts(solids)
    pairs = overlaps(solids,rows)
    assert [row["volume"] for row in pairs] == pytest.approx([4,0,0])
    expected = SimpleNamespace(parts=tuple(
        Part(str(i),row["volume"],row["bounds"]) for i,row in enumerate(rows)),
        tolerance=0.05)
    result = {"measured":{"parts":rows},"step_parts":rows,"overlaps":pairs}
    assert len(assembly_errors(expected,result)) == 1
