# Through-cut patterns and redirects

A through cut has no fixed cutter depth. The CAD engine must cut all the intended material, including when a pattern is expanded into several cuts, or when the plate thickness changes.

- Compare a native grid with a nested pattern, including skipped positions.
- Verify the chamfered and untouched rims separately.
- Mirror a nested pattern and check all twelve holes.
- Cut two separated plates from a face or a free plane.
- Rotate a through cut by 90 degrees: the new direction crosses a different thickness.
- Compare a through cut with a fixed-depth cutter after native parameter edits.

[Behave specification](../../features/through_patterns.feature) · [Independent verification](verify.py) · [CBF through-cut architecture](https://github.com/brainboxemb/lib.py.cad.cbf/blob/cb2b15fa9f773b11454d6a43e35eeae9f8c9cacc/docs/architecture/through.md)

## Mirrored through-cut failure isolation

The existing mirrored-rows test fails in MitCAD and passes in SolidCraft. The following controls retain its intended geometry (except the single-row control) while changing only the operation under investigation:

| Control | What changes |
| --- | --- |
| mirrored-rows-single | Remove the second pattern direction. |
| mirrored-rows-plane | Use a free two-sided sketch plane instead of the plate face. |
| mirrored-rows-explicit | Make the second set of cuts without reflection. |
| mirrored-rows-finite | Keep pattern and mirror but use finite solid cutters. |

These are diagnostic variants of the same design, not additional distinct practical models. The original case and its expectations remain unchanged.

An asymmetric L-shaped cut also tests whether a mirror preserves the world Y
coordinates. An independently drawn pair of L-shapes is the reference. Unlike
two symmetric rows of circles, this geometry exposes a wrong in-plane axis.
