"""Independent geometry and scope tests for assembly motion."""

from types import SimpleNamespace
import pytest

from cases import all_cases
from cases.acrylic_letter.motion import CASES, checks
from verification.motion import box, section_prism, intersection, move, outside, identify, evaluate_motion


def test_section_contains_continuous_translation():
    """Both the initial section containment and swept interference matter."""
    body = box((0,0,0),(2,2,2))
    initial = section_prism(body,1,1,0,2)
    envelope = section_prism(body,1,1,0,6)
    assert outside(body,initial) == pytest.approx(0,abs=1e-8)
    assert outside(move(body,(0,3.7,0)),envelope) == pytest.approx(0,abs=1e-8)
    assert intersection(envelope,box((2,0,0),(3,6,2))) == 0
    assert intersection(envelope,box((1,3,0),(3,4,2))) == pytest.approx(2)
    # A thin obstacle can be missed by checking just the two endpoints.
    obstacle = box((0.5,2.1,0),(1.5,2.2,2))
    assert intersection(body,obstacle) == 0
    assert intersection(move(body,(0,4,0)),obstacle) == 0
    assert intersection(envelope,obstacle) == pytest.approx(0.2)


def test_identify_matches_named_placements_not_order():
    """The two equally sized solids must remain separate occurrences."""
    a = box((0,0,0),(2,2,2))
    b = box((4,0,0),(6,2,2))
    expected = [SimpleNamespace(name="left",volume=8,bounds=((0,0,0),(2,2,2))),
                SimpleNamespace(name="right",volume=8,bounds=((4,0,0),(6,2,2)))]
    assert identify([b,a],expected,0.05)["left"].IsSame(a)
    with pytest.raises(ValueError):
        identify([a,a],expected,0.05)


def test_motion_scope_and_missing_results(tmp_path):
    """The same original checks apply to both CAD engines, even if a build failed."""
    known = {case.id:case for case in all_cases()}
    for id,variant in CASES.items():
        names = {p.name for p in known[id].parts}
        for kind,moving,*args in checks(variant):
            assert moving in names
            assert set((args[0],) if kind=="stop" else args[0]) <= names-{moving}
    rows = evaluate_motion(tmp_path,all_cases())
    assert len(rows) == 8
    assert all(row["status"] == "blocked" for row in rows)
