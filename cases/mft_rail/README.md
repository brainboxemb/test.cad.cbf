# MFT rail parts

Actual parts from the [Simple MFT assembly](https://github.com/brainboxemb/catalog.cad.cbpf/tree/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/assemblies/simple_mft_assembly/), not the smaller earlier Corner Bracket family.

- Replaceable quarter-circle corner insert, exact R18 outside arc, diagonal semicircular notch, two lips and two click lugs, R0.8 concave lip roots.
- Front/rear open-frame corner bracket: two rounded windows, asymmetric 75/145 mm arms, 6 mm foot, four patterned rail bores and M8 driver access with flat washer seat.
- Front/rear seam supports: 125 mm base, asymmetric pad position, rounded window and two rail bores.

The insert has explicit reflected profiles and a separate native mirror route; its sharp variant isolates root fillet selection. The CBF corner rear uses a rotated mirror plane expressed as rotation, cardinal mirror and rotation. Bracket sketches follow the independent CadQuery reference's rounded vertex indices; native selective top and bottom chamfers and bore patterns remain in the model. CBF's existing edge selection may not address every generated edge. The original geometry is not simplified to avoid these failures. Both backend tests are required.

See [reference/README.md](reference/README.md) for calculation sources and the retained original STEP and YAML. Geometry, parameter changes, native pattern feature count and model history are tested independently. ## Completed native tests

[Run 52950240842](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52950240842), pinned CBF ce65d555, runtime v0.3.20.

| Case | SolidCraft | MitCAD |
| --- | --- | --- |
| Insert | 7/7 states | 7/7 states |
| Insert, mirrored | 7/7 states | Build fails (QF-009) |
| Insert, sharp | 5/5 states | 5/5 states |
| Corner bracket, front | 9/9 states | 9/9 states |
| Corner bracket, rear | 9/9 states | 9/9 states |
| Seam support, front | 9/9 states | 9/9 states |
| Seam support, rear | 9/9 states | 9/9 states |

All 13 successfully built models and their 90 native edits passed
the independent volume, bounds, solid count and point checks. The four
bracket designs use actual native feature patterns on both backends.
The original mirrored insert failure is retained, not accepted.

Independent whole-shape checks on the actual run's downloaded STEP files
using OCP 7.9.3.1 found zero directional material difference in all six
cross-backend comparisons, the SolidCraft mirrored/explicit pair and
all 13 return-to-start comparisons. The corresponding 22 comparison
rows are registered in verification/comparisons.json (20 locally passed,
two missing exports for the failed MitCAD mirrored insert). The new
combined CI run will repeat them using the pinned verification version.

The historical insert STEP is included in the whole-shape comparison using
its catalog-documented +26.8 mm Z translation. Its source bytes and the
current catalog nominal expectations are unchanged. The new comparison
must be confirmed in CI.

