# Selected SolidCraft upstream regressions

The upstream repository contains 91 oracle recipes at the pinned commit 90264cb2467e117663a5d322ad27c3f5b7319b68, plus dedicated bug reproductions and historical design files. The first four were selected because they exercise geometry and feature selection rather than UI, file-format migration or unsupported sheet metal.

| Upstream | Original route | Separate diagnostic control |
| --- | --- | --- |
| [38](https://github.com/tangency-labs/solidcraft/tree/90264cb2467e117663a5d322ad27c3f5b7319b68/tests/oracle/38-coincident-cylinders) | Join overlapping equal-radius circle extrusions | Native cylinders |
| [42](https://github.com/tangency-labs/solidcraft/tree/90264cb2467e117663a5d322ad27c3f5b7319b68/tests/oracle/42-overlapping-patterns) | Rectangular and circular feature patterns of intersecting holes | Explicit same ordered cuts |
| [34](https://github.com/tangency-labs/solidcraft/tree/90264cb2467e117663a5d322ad27c3f5b7319b68/tests/oracle/34-chamfer-then-fillet) | Chamfer four vertical edges then fillet entire octagonal top | Sketch octagon before fillet |
| [616](https://github.com/tangency-labs/solidcraft/blob/90264cb2467e117663a5d322ad27c3f5b7319b68/examples/regressions/lid_ribs_flush_with_window.json) | Rounded lid, skirt, window, slot, notch and four flush joins | Native feature patterns of the same ribs |

All original dimensions and material are retained. The source recipes are not executed through CBF. Each case is an ordinary CBF model, with the original operation order where the API allows it. The controls separate geometric capability from feature-history and edge-selection capability; they do not replace the original route. Both engines have the same independent expectations. Each model adds one editable dimension and restoration.

The original oracle checks include surface area and, in some cases, topology counts. Here volume, bounds, local material, single-solid validity, native pattern sources and complete STEP material differences are checked. Backend-specific face/edge counts are not yet compared. No native CAD outcome has been established for the new cases.

See [reference](reference/README.md) for source provenance, license and independent calculations.
