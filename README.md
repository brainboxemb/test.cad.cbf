# CBF test results

CBF revision: `eb07861cd96d7564cf861020e3c346ba76b02304`
Suite revision: `0227144de4e67cb3c94f1d97b1cf7149dea65d8e`
CAD container tag: `v0.3.20`

**Scope: full — 514/514 registered cases; solidcraft, mitcad.**
Full suite requested
Only comparisons with all required cases and backends in scope are evaluated.

CI success indicates a complete execution and report, not that all CAD tests passed. The results below retain individual failures.

[Actions run and STEP files](https://github.com/brainboxemb/test.cad.cbf/actions/runs/53276740983)

[HTML results](index.html) · [Failed and missing cases](failures.md) · [Findings and decisions](findings.md) · [Capability inventory](capabilities.md) · [Native history review](native_history_review.md) · [Whole-shape comparisons](equivalence.md) · [Assembly motion](motion.md)

| Backend | Pass | Unexpected fail/error | Documented open | Accepted limitation | Unexpected pass | Not run/other |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| solidcraft | 492 | 11 | 11 | 0 | 0 | 0 |
| mitcad | 482 | 8 | 16 | 0 | 8 | 0 |

Nominal assembly motion (separate from scenario counts): 1 blocked, 7 passed.

Whole-shape comparisons (separate from scenario counts): 3 blocked, 146 equal.

CAD sessions (one per backend unless recovery is needed):

- solidcraft: 1 starts, 0 recovery attempts, 915.323 s.
- mitcad: 1 starts, 0 recovery attempts, 765.21 s.

Documented/open and accepted limitations are not counted as passes. Raw Behave failures remain failures.

**105 design groups · 514 scenarios per backend.**
A design group is a shared test concept; the scenario count includes its variants.

## Basic operation verification

| Family | Design groups | Scenarios | SolidCraft pass | MitCAD pass |
| --- | ---: | ---: | ---: | ---: |
| [Boolean combinations](combining/README.md) | 1 | 66 | 66 | 66 |
| [Spatial booleans](combining_3d/README.md) | 1 | 48 | 48 | 48 |
| [Selective edge finishing](edges/README.md) | 1 | 64 | 64 | 64 |
| [Merged faces](topology/README.md) | 1 | 12 | 12 | 12 |
| [Clipped merged faces](clipped_faces/README.md) | 1 | 16 | 15 | 16 |
| [Mirror and edge selection](patterns/README.md) | 1 | 24 | 24 | 24 |
| [Split and cut](split/README.md) | 1 | 24 | 24 | 24 |
| [Named sketch faces](sketch_faces/README.md) | 1 | 32 | 32 | 32 |
| [Shell of joined bodies](shell/README.md) | 1 | 12 | 12 | 12 |
| [Complete multi-region extrusion](multi_region_extrusion/README.md) | 1 | 3 | 2 | 2 |
| [Patterned sketch extrusion](patterned_sketch_extrusion/README.md) | 1 | 2 | 2 | 2 |

## Native CAD behavior and regressions

| Family | Design groups | Scenarios | SolidCraft pass | MitCAD pass |
| --- | ---: | ---: | ---: | ---: |
| [Earlier geometry regressions](regression/README.md) | 4 | 12 | 12 | 12 |
| [Native parameter and configuration edits](parameter_edits/README.md) | 8 | 17 | 11 | 15 |
| [Native command history](native_history/README.md) | 2 | 7 | 7 | 7 |
| [Editable dimensions and operations](parameter_primitives/README.md) | 12 | 12 | 12 | 12 |
| [Through-cut patterns](through_patterns/README.md) | 6 | 20 | 20 | 16 |
| [Upstream CBF issue reproductions](upstream_regressions/README.md) | 2 | 4 | 4 | 3 |
| [Public API geometry](api_geometry/README.md) | 5 | 7 | 7 | 7 |

## Practical parts and assemblies

| Family | Design groups | Scenarios | SolidCraft pass | MitCAD pass |
| --- | ---: | ---: | ---: | ---: |
| [Worktop](worktop/README.md) | 1 | 12 | 12 | 12 |
| [Composite parts and assemblies](composite_models/README.md) | 11 | 11 | 11 | 10 |
| [Native feature chains](feature_chains/README.md) | 5 | 14 | 14 | 11 |
| [Catalog Corner Bracket](corner_bracket/README.md) | 1 | 11 | 5 | 5 |
| [Acrylic Letter Clamp](acrylic_letter/README.md) | 11 | 22 | 22 | 18 |
| [MFT Flex Bench Dog](flex_bench_dog/README.md) | 3 | 7 | 6 | 6 |
| [MFT rail corner insert and brackets](mft_rail/README.md) | 3 | 7 | 7 | 6 |
| [Bathroom Gap Shelf](bathroom_shelf/README.md) | 7 | 16 | 16 | 16 |
| [HUB75 Panel](hub75_panel/README.md) | 3 | 6 | 6 | 6 |
| [SolidCraft upstream regressions](solidcraft_oracle/README.md) | 4 | 8 | 8 | 8 |
| [Guide Rail Square](guide_rail_square/README.md) | 4 | 14 | 8 | 8 |
| [Actual tutorial brackets](tutorial_brackets/README.md) | 2 | 4 | 3 | 2 |

