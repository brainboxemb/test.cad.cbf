"""Check the new independent analytic targets without either CAD engine."""
from math import isclose, pi

from cases.upstream_regressions.verify import cases, pocket_hole, room


def test_pocket_floor_bore_volume_and_location():
    """The bore removes only the four millimeters below the pocket."""
    volume, bounds, points = pocket_hole()
    assert isclose(volume, 2496 - 9*pi)
    assert bounds == ((-8, -15, -6), (8, 15, 0))
    probes = dict(points)
    assert not probes[(0, 0, -5)]
    assert not probes[(1.4, 0, -3)]
    assert probes[(1.6, 0, -3)]
    assert not probes[(4, 5, -1)]
    assert probes[(4, 7, -1)]


def test_anchored_room_changes_only_rear():
    """Small and Medium have the same front and bottom but different rear faces."""
    for guide, expected_volume in ((4, 135), (6, 235)):
        volume, bounds, points = room(guide)
        assert isclose(volume, expected_volume)
        assert bounds == ((-5, 2.3, 0), (5, guide + 1, 5))
        probes = dict(points)
        assert not probes[(0, 2, 2.5)]
        assert probes[(0, 2.4, 2.5)]
        assert probes[(0, 6.9, 2.5)] == (guide == 6)
    for case in cases():
        if case.edits:
            assert len(case.edits) == 4
            assert case.edits[-1].volume == case.volume
            assert case.edits[-1].bounds == case.bounds
            assert case.edits[-1].probes == case.probes
