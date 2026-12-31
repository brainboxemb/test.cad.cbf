# HUB75 Panel

Both original catalog representations at commit f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5 are retained. The purchased panel has fixed measured dimensions; no user parameters are introduced.

- Basic: the original 159.7 × 319.71 × 14.5 mm envelope, rotated into the cabinet frame.
- Detailed: all four rounded electronics bays, six mounting tubes, six reinforcement bosses, two locator pins, both side trims, three connector envelopes and four direction marks.
- Native Hole alternative: uses face-based drilling for reliefs, six counterbores and six final blind holes. The cylinder-cut control retains all 24 source bore removals in their original order. The native alternative combines each boss's two bores into one counterbore; it does not group or reorder overlapping supports.
- Tapered primitive: separate full detailed control rather than the original upper draft.

The housing and complete detailed models retain one component, with no child components. The geometry tests include independent per-body bounds and volumes, all 210 local material checks, pairwise overlap and native save/reopen with empty user parameter tables. The six blind cylindrical walls must match center, radius, Z=2–15 mm and full cylinder area before and after reopen. The saved native hole route must contain 18 Hole features, and the original draft routes must not contain lofts. The original source includes different colors for the housing and arrows; CBF exposes component-level color, so the detailed models use gray at component level. The original white marks remain separate solids, not separate child components. Per-body appearance equivalence is not asserted. Basic retains its original color.

See [reference](reference/README.md) for the independent source and calculations. ## First complete native runs

[Run 52968811978](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52968811978),
CBF ce65d555: all six models build on both backends. MitCAD passes all six
scenarios including save/reopen. SolidCraft passes five of six; Basic's
geometry and reopen pass, but the test reader incorrectly assumed a
column-vector transform. The actual saved SolidCraft matrix is a row-vector
matrix; its normalized pose matches the catalog. The test reader is corrected
and includes a dedicated nonidentity-matrix unit test. The complete rerun
against the now-current main pin 912e4666 is still pending.

All 108 individual solids across both original and reopened STEP exports
were matched against the independent CadQuery reconstruction, with zero
directional material difference. All six blind cylindrical walls in each
of the 20 housing-containing exports match exact centers, radius, axial
extent and area. Saved native documents have 18 actual Hole features in
the Hole alternative, no lofts in the draft routes, one wedge in the
SolidCraft tapered control and one loft in the MitCAD tapered control.
The geometry is equal; the different native construction is recorded.
The new automated wall and feature-count checks repeat those observations.

The source geometry and fixed parameter tables are retained. The original
per-body color difference remains the documented limitation; the original
catalog and CBF code have not changed.
