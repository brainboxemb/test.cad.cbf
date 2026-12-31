# MFT rail parts

Actual parts from the [Simple MFT assembly](https://github.com/brainboxemb/catalog.cad.cbpf/tree/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/assemblies/simple_mft_assembly/), not the smaller earlier Corner Bracket family.

- Replaceable quarter-circle corner insert, exact R18 outside arc, diagonal semicircular notch, two lips and two click lugs, R0.8 concave lip roots.
- Front/rear open-frame corner bracket: two rounded windows, asymmetric 75/145 mm arms, 6 mm foot, four patterned rail bores and M8 driver access with flat washer seat.
- Front/rear seam supports: 125 mm base, asymmetric pad position, rounded window and two rail bores.

The insert has explicit reflected profiles and a separate native mirror route; its sharp variant isolates root fillet selection. The CBF corner rear uses a rotated mirror plane expressed as rotation, cardinal mirror and rotation. Bracket sketches follow the independent CadQuery reference's rounded vertex indices; native selective top and bottom chamfers and bore patterns remain in the model. CBF's existing edge selection may not address every generated edge. The original geometry is not simplified to avoid these failures. Both backend tests are required.

See [reference/README.md](reference/README.md) for calculation sources and the retained original STEP and YAML. Geometry, parameter changes, native pattern feature count and model history are tested independently. New CAD results are pending.
