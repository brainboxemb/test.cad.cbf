"""Collect the test families without importing CBF or a CAD program."""

from cases import (
    combining, combining_3d, edges, topology, patterns, regression, split,
    sketch_faces, shell, worktop, clipped_faces,
)

FAMILIES = (
    combining, combining_3d, edges, topology, patterns, regression, split,
    sketch_faces, shell, worktop, clipped_faces,
)


def all_cases():
    """Return all cases in stable order; duplicate IDs are a suite error."""
    result = [case for family in FAMILIES for case in family.cases()]
    assert len({case.id for case in result}) == len(result), "Duplicate case ID"
    return sorted(result, key=lambda case: case.id)
