# Acrylic Letter Clamp — original catalog tests

The original [catalog owner](https://github.com/brainboxemb/catalog.cad.cbpf/tree/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/components/acrylic_letter_clamp) was parked by [change 0179](https://github.com/brainboxemb/catalog.cad.cbpf/blob/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/docs/dhf/changes/0179-park-acrylic-letter-clamp.md). All three designs and independent references remain available. No change to its activation or product development is needed for testing CBF.

This first pair of scenarios retains the original side-dovetail variant:

- **Side jaw:** the original 54 mm extruded retaining lip and dovetail profile, with all 27 prism edges selected for R0.2 rounding in one operation. Original independent volumes and bounds, including the original four extension/radius edits.
- **Side frame before rounding:** the original 56 mm hooked frame with X openings, four retaining pads and two longitudinal guide cuts. This is explicitly an intermediate, not a substitute for the original all-edge-rounded frame.

The full frame requires selecting generated intersection edges after multiple cuts. CBF issue [#78](https://github.com/brainboxemb/lib.py.cad.cbf/issues/78) remains open. The next steps are the complete final frame and assembly, then the top and vertical-side variants, including per-part bounds and volumes, linked jaw/rail occurrences and interference checks. Text/font and assembly checks must retain the original independent references. No physical fit, load or insertion claim follows from these two subpart tests.

Source geometry is adapted from the original CC-BY-NC-SA-4.0 catalog models; the original license applies to these model adaptations. Test data uses the published independent reference. No original catalog files are modified.

[Behave specification](../../features/acrylic_letter.feature) · [Verification](verify.py)

## First test results

[Run 52920245081](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52920245081):
Both the original rounded jaw (all 27 edges, all four native edits) and the
original sharp frame intermediate passed SolidCraft and MitCAD. The complete
suite measured 403/416 and 400/416 passes, with 25 infrastructure tests passing.

The full side frame now attempts the final fillet in one native operation by
selecting all edges around the surviving stock and cutter faces. Its target
is the original independent rounded volume, not the sharp intermediate.
The complete assembly uses the same dimensions, two linked jaw occurrences,
wood and native DejaVu Sans Bold H. The original four extension/radius edits
are specified for frame and assembly. A new independent assembly checker
matches each solid's volume and world bounds, and measures all ten pairwise
STEP intersection volumes against the original 1e-7 mm³ limit. This checks
geometry, not native occurrence identity or a swept insertion path.

## Vertical side guide

Three further standalone models retain the inward-insertion design: the X
bridge, one side rail and one retaining jaw. Their final edge rounds and
original wall, radius and clearance edit targets come from the independent
inward_jaw_reference.py and transverse_dovetail.expected.yml. The rail and
jaw collect edges from surviving source faces rather than use a nonexistent
all-edge selector. These are attempts to reproduce the original rounded
parts; the final seven-solid assembly and insertion path are not yet tested.

## All three original designs

Run 52921546871 confirms all five Side Dovetail scenarios on both backends,
including the original final rounds and all four assembly edits. All individual
part volumes and placements agree; all ten interference checks pass in each
state. Suite totals: SolidCraft 406/419, MitCAD 403/419; 27 infrastructure tests.

The full seven-solid inward-insertion assembly is now implemented. The original
seven edits change wall thickness, radius and tooth clearance, with all 21
part pairs checked at each state. The original Top Dovetail model uses native
sketch rounds, a rounded blank, drafted socket/teeth, mirrored cuts and
count-dependent feature patterns. The original six edits and five-solid
assembly are specified. The two fixed-three-count loft controls use the exact
planar cross-sections from the independent catalog reference; they do not prove
native draft or editable count support. All these new results remain unverified
until both CAD runs finish. The catalog remains parked and unchanged.

Each of the three assemblies also has a separate native file test. It saves
the nominal document, reopens it without replaying the source, makes the first
original parameter edit, and saves and reopens the changed document. All part
geometry and interference requirements apply at the reopened states. The other
original edits remain in the full assembly test. Native occurrence identity
and swept or sampled insertion motion are not established by these checks.

## Complete assembly test results

[Run 52932092613](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52932092613)
confirms all 17 acrylic scenarios on SolidCraft, and 13 on MitCAD.

| Assembly | SolidCraft | MitCAD |
| --- | --- | --- |
| Side, all four edits and native reopen | Pass | Pass |
| Vertical, all seven edits and native reopen | Pass | Pass |
| Top, all six edits and native reopen | Pass | Refused by CBF pattern planning |
| Fixed-count top loft frame and jaw, all four ratio/land edits | Pass | Pass |

The top refusal is before engine transmission. It occurs because the CBF
MitCAD translator cannot repeat a separate drafted tool as a direct feature
step (QF-007). A complete fixed-count loft assembly and direct patterned-loft
frame, jaw and assembly are now separate controls. The latter preserve all six
original edits, including count, and have a native reopen scenario. They are
not replacements for the original draft-based tests. New results are pending.

## Native component definitions and nominal insertion

The native file checks now inspect the saved component and feature IDs,
occurrence parents and placements, and the original editable parameter
table before and after the first original edit. The same shared definitions
must persist. This supplements the independent geometry checks.

The original insertion reference checks are now also run on nominal STEP
assemblies. The side jaw and center bridge have continuous conservative
section-prism checks; the inward jaw and top jaw use the original sampled
positions. Wood and acrylic have conservative rectangular envelopes in the
vertical variant, and the three geometric retention stops must obstruct
the specified movement. Only nominal motion is checked; the complete original
edit sequences retain all per-state static interference requirements.
The motion report distinguishes clearance, interference, blocked and
kernel-error results. It does not claim physical insertion or strength.

## Reproduce the independent calculations

See [reference/README.md](reference/README.md) for the calculation sources, commands and provenance.
