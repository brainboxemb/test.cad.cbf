"""Collect the independent verifiers without importing a CAD program."""

from cases.combining import verify as combining
from cases.combining_3d import verify as combining_3d
from cases.edges import verify as edges
from cases.topology import verify as topology
from cases.patterns import verify as patterns
from cases.regression import verify as regression
from cases.split import verify as split
from cases.sketch_faces import verify as sketch_faces
from cases.shell import verify as shell
from cases.worktop import verify as worktop
from cases.clipped_faces import verify as clipped_faces

from cases.parameter_edits import verify as parameter_edits
from cases.native_history import verify as native_history

from cases.parameter_primitives import verify as parameter_primitives

from cases.through_patterns import verify as through_patterns

from cases.composite_models import verify as composite_models

from cases.feature_chains import verify as feature_chains

from cases.corner_bracket import verify as corner_bracket

from cases.acrylic_letter import verify as acrylic_letter

from cases.flex_bench_dog import verify as flex_bench_dog

from cases.mft_rail import verify as mft_rail

from cases.bathroom_shelf import verify as bathroom_shelf

from cases.hub75_panel import verify as hub75_panel

from cases.solidcraft_oracle import verify as solidcraft_oracle

from cases.guide_rail_square import verify as guide_rail_square

from cases.upstream_regressions import verify as upstream_regressions

from cases.api_geometry import verify as api_geometry

from cases.multi_region_extrusion import verify as multi_region_extrusion

from cases.patterned_sketch_extrusion import verify as patterned_sketch_extrusion

from cases.tutorial_brackets import verify as tutorial_brackets

FAMILIES = (
    combining, combining_3d, edges, topology, patterns, regression,
    split, sketch_faces, shell, worktop, clipped_faces, parameter_edits, native_history, parameter_primitives, through_patterns, composite_models, feature_chains, corner_bracket, acrylic_letter, flex_bench_dog, mft_rail, bathroom_shelf, hub75_panel, solidcraft_oracle, guide_rail_square, upstream_regressions, api_geometry, multi_region_extrusion, patterned_sketch_extrusion, tutorial_brackets,
)


def all_cases():
    """Return all cases in stable order; duplicate IDs are a suite error."""
    result = [case for family in FAMILIES for case in family.cases()]
    assert len({case.id for case in result}) == len(result), "Duplicate case ID"
    return sorted(result, key=lambda case: case.id)
