"""Collect the test families without importing CBF or a CAD program."""

from cases import combining, edges, topology, patterns, regression


def all_cases():
    """Return all cases in stable order; duplicate IDs are a suite error."""
    result = [
        case
        for family in (combining, edges, topology, patterns, regression)
        for case in family.cases()
    ]
    assert len({case.id for case in result}) == len(result), "Duplicate case ID"
    return sorted(result, key=lambda case: case.id)
