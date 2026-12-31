"""Independent checks for the new analytic geometry, without a CAD engine."""
from math import isclose, pi, radians, tan

from cases.api_geometry.verify import (
    cases, compensated_ring, correction, counterbore, countersink, drill_point, scaled,
)


def test_native_hole_analytic_targets():
    """Check closed-form volume for two heads or conical drill points."""
    assert isclose(countersink(10,90)[0],
                   28800 - 2*pi*(6.25*9.5 + 2.5*(25+12.5+6.25)/3))
    assert isclose(counterbore(5,10,2.5)[0],28800 - 2*pi*(25*2.5+6.25*9.5))
    assert isclose(drill_point(5,118)[0],
                   28800 - 2*pi*9*(5+1/tan(radians(59))))


def test_scale_order_keeps_anchor_and_changes_existing_hole():
    """Check fixed world bounds and material at each candidate hole center."""
    before, after = scaled(False), scaled(True)
    assert before[1] == after[1] == ((-8,-6,2),(22,0,18))
    assert isclose(before[0],2880-36*pi)
    assert isclose(after[0],2880-27*pi)
    assert not dict(before[2])[(11,-3,10)]
    assert dict(before[2])[(13,-3,10)]
    assert not dict(after[2])[(13,-3,10)]
    assert dict(after[2])[(11,-2.1,10)]


def test_compensation_limits_and_return():
    """Both clamp branches and one-sided height have independent targets."""
    assert isclose(correction(8),0.15)
    assert isclose(correction(20),0.2)
    assert isclose(correction(50),0.3)
    volume,bounds,_ = compensated_ring(20,10,10)
    assert isclose(volume,pi*(9.8**2-5.15**2)*9.85)
    assert bounds == ((-9.8,-9.8,0),(9.8,9.8,9.85))
    for case in cases():
        for state in (case,*case.edits):
            assert len({point for point,_ in state.probes}) == len(state.probes)
        if case.edits:
            assert case.edits[-1].volume == case.volume
            assert case.edits[-1].bounds == case.bounds
            assert case.edits[-1].probes == case.probes
