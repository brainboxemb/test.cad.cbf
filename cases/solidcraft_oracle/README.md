# Selected SolidCraft upstream regressions

The upstream repository contains 91 oracle recipes at the pinned commit 90264cb2467e117663a5d322ad27c3f5b7319b68, plus dedicated bug reproductions and historical design files. The first four were selected because they exercise geometry and feature selection rather than UI, file-format migration or unsupported sheet metal.

| Upstream | Original route | Separate diagnostic control |
| --- | --- | --- |
| [38](https://github.com/tangency-labs/solidcraft/tree/90264cb2467e117663a5d322ad27c3f5b7319b68/tests/oracle/38-coincident-cylinders) | Join overlapping equal-radius circle extrusions | Native cylinders |
| [42](https://github.com/tangency-labs/solidcraft/tree/90264cb2467e117663a5d322ad27c3f5b7319b68/tests/oracle/42-overlapping-patterns) | Rectangular and circular feature patterns of intersecting holes | Explicit same ordered cuts |
| [34](https://github.com/tangency-labs/solidcraft/tree/90264cb2467e117663a5d322ad27c3f5b7319b68/tests/oracle/34-chamfer-then-fillet) | Chamfer four vertical edges then fillet entire octagonal top | Sketch octagon before fillet |
| [616](https://github.com/tangency-labs/solidcraft/blob/90264cb2467e117663a5d322ad27c3f5b7319b68/examples/regressions/lid_ribs_flush_with_window.json) | Rounded lid, skirt, window, slot, notch and four flush joins | Native feature patterns of the same ribs |

All original dimensions and material are retained. The source recipes are not executed through CBF. Each case is an ordinary CBF model, with the original operation order where the API allows it. The controls separate geometric capability from feature-history and edge-selection capability; they do not replace the original route. Both engines have the same independent expectations. Each model adds one editable dimension and restoration.

The original oracle checks include surface area and, in some cases, topology counts. Here volume, bounds, local material, single-solid validity, native pattern sources and complete STEP material differences are checked. Backend-specific face/edge counts are not yet compared. ## First targeted run and corrections

[Run 52976545947](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52976545947)
ran exactly the eight new scenarios on each CAD engine, not the other 472.
All 54 infrastructure tests passed. Both coaxial and both chamfer/fillet
routes passed on both engines, including all their native edits. The
remaining four cases per backend failed for two different reasons:

- The overlapping-pattern volumes and complete material comparisons matched,
  but some local classifications on exact tangent-aligned rays were wrong.
  The independent OCP classifier on the analytically correct CadQuery
  geometry reproduced this problem at those coordinates. A small off-axis
  sampling displacement and half-step angular phase avoid these degenerate
  classifier rays. The analytic expectation is recomputed at every new
  location; the hole geometry and volume tolerance have not changed.
- Both lid routes had an extra 2787.6 mm³. The initial port authored two
  rectangles as separate sketch profiles rather than explicitly subtracting
  the inner rectangle. The port now uses the documented CBF profile
  subtraction syntax, preserving the original skirt ring.

The first run's 32 whole-material comparisons passed, including the two
incorrect lid routes: comparison between equally wrong models is not
evidence of correct absolute geometry. Independent analytic targets caught
the port error. The corrected eight cases passed on both native CAD programs.

The checked-in independent CadQuery replay was run locally for eight
distinct geometry states: all volumes, bounds, solid counts and 2854 local
material classifications passed with the revised points.

See [reference](reference/README.md) for source provenance, license and independent calculations.

## Completed targeted results

[Run 52977391875](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52977391875)
passes 8/8 scenarios on each backend, all 32 native parameter edits,
and all 32 registered whole-material comparisons. The actual eight-case
CAD sessions took 14.61 seconds on SolidCraft and 5.114 seconds on MitCAD.
The other 472 cases were not run in this PR. All 54 infrastructure tests
passed.

Independent full-material checks of the actual downloaded STEP exports
against the eight CadQuery reference solids give zero directional
difference for all 48 model/edit/restoration states. No geometry or
expected volume is derived from CBF output. The original source and
historical evidence are preserved. No CBF or upstream change was made.
