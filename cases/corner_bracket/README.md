# Catalog Corner Bracket

This is the actual [CBPF Corner Bracket](https://github.com/brainboxemb/catalog.cad.cbpf/blob/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/components/corner_bracket/cbpf/corner_bracket.py), not the simpler MFT bracket. All three original design variants retain the 60 × 60 mm arms, 24 mm width, 12 mm wall, R4/4 mm/ sharp inner corner, outer 6 mm bevel, 3 mm arm-end bevels, 2 mm broad-face bevels, 0.6 mm print relief and four stepped M5 seats.

CBF does not expose a direct equivalent to CBPF's `Edges.from_operation(...)` (see [#78](https://github.com/brainboxemb/lib.py.cad.cbf/issues/78)). The complete ports therefore place the three outer/arm-end bevel faces in the named outline. One R4 route retains the native inner fillet; the alternative uses an explicitly named arc. The inner chamfer variant names its bevel in the outline. The side bevel and print-relief operations remain native and selective. The first attempt is an unqualified port, not a claim that the resulting tip junctions are identical.

Both revolved seats retain the full stepped axial section, using local revolve axes and transformed placements, followed by two native feature patterns. The original source uses arbitrary AxisLine origins; CBF uses sketch-local axes.

The original independent volumes and dimensions are unchanged (0.01 mm³ and 0.0001 mm). The fillet port also follows nine cumulative native parameter changes using the original catalog volume-delta formula. Both R4 candidates are compared against the immutable historical production STEP with the catalog's 0.05 mm³ reference tolerance. Reference STEP origin and license are recorded in reference/README.md. The stage controls isolate the original native corner machining and the screw seats without broad-face finishing; they are not substitutes for the full model.

[Behave specification](../../features/corner_bracket.feature) · [Verification](verify.py)
