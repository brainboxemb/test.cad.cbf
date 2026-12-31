# Acrylic Letter Clamp — original catalog tests

The original [catalog owner](https://github.com/brainboxemb/catalog.cad.cbpf/tree/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/components/acrylic_letter_clamp) was parked by [change 0179](https://github.com/brainboxemb/catalog.cad.cbpf/blob/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/docs/dhf/changes/0179-park-acrylic-letter-clamp.md). All three designs and independent references remain available. No change to its activation or product development is needed for testing CBF.

This first pair of scenarios retains the original side-dovetail variant:

- **Side jaw:** the original 54 mm extruded retaining lip and dovetail profile, with all 27 prism edges selected for R0.2 rounding in one operation. Original independent volumes and bounds, including the original four extension/radius edits.
- **Side frame before rounding:** the original 56 mm hooked frame with X openings, four retaining pads and two longitudinal guide cuts. This is explicitly an intermediate, not a substitute for the original all-edge-rounded frame.

The full frame requires selecting generated intersection edges after multiple cuts. CBF issue [#78](https://github.com/brainboxemb/lib.py.cad.cbf/issues/78) remains open. The next steps are the complete final frame and assembly, then the top and vertical-side variants, including per-part bounds and volumes, linked jaw/rail occurrences and interference checks. Text/font and assembly checks must retain the original independent references. No physical fit, load or insertion claim follows from these two subpart tests.

Source geometry is adapted from the original CC-BY-NC-SA-4.0 catalog models; the original license applies to these model adaptations. Test data uses the published independent reference. No original catalog files are modified.

[Behave specification](../../features/acrylic_letter.feature) · [Verification](verify.py)
