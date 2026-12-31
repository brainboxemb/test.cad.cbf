# Guide Rail Square

The [original catalog](https://github.com/brainboxemb/catalog.cad.cbpf/tree/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/subassemblies/guide_rail_square/) has two ribbed printable parts, two guides at 3 degrees to the rail, and a fixed reference Festool rail. These models include the complete base and jaw, all transverse and diagonal ribs, the original 45 degree locator ramp and both key end lead-ins. The printed-pair diagnostics are retained. The complete fixed-dimension assembly cases add the original 300 mm measured aluminum reference rail, including all 59 section vertices.

The original guide has R0.6 shoulders, R0.8 feet, an R0.5 groove entrance and a 0.4 mm floor clearance. The original key ends are perpendicular to the plate edges and have a 1.5 mm lead-in on both ends plus four 0.25 mm upright edge chamfers per key. The CBF Dovetail API defines a common radius and normal-to-wall clearance, with a different end lead convention. The native API candidate uses width 16.8 mm, height 5.25 mm, neck 1.25 mm, angle atan(1/0.6), radius 0.6 mm and clearance 0.35 mm. Its actual groove depth is 5.6 mm instead of 5.4 mm. The independent square-ended clip keeps both original 1.5 mm lead-ins; the candidate omits the small 0.25 mm end-side chamfers because the API exposes a grouped side face. It is not a drop-in equivalent.

| Part | Original nominal volume (mm³) | API candidate (mm³) |
| --- | ---: | ---: |
| Base | 152765.844 | 152371.168 |
| Jaw | 88063.353 | 88145.606 |

The independent CadQuery reconstruction reproduces the original group-edit checkpoints within the original 0.05 mm³ tolerance. For the jaw the simultaneous chamfer kernel's miter differs by approximately 0.0083 mm³ at nominal size; the catalog value is retained. The independent printed assemblies show zero overlap at -3, 0 and 20 mm travel in both designs. Native CBF builds and individual edit states are separate tests and are not yet confirmed.

See [reference/README.md](reference/README.md) for executable calculations and original source provenance. The catalog is unchanged.

## Linked diagonal rib angle: first CAD result

[Run 52962528472](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52962528472)
refuses all six linked-dimension cases before sending a model to MitCAD.
The angle of each diagonal rib depends on the span and width, and CBF
refuses a parameter-linked `rotate(z=angle)`. This is the actual use case
for [CBF issue #77](https://github.com/brainboxemb/lib.py.cad.cbf/issues/77).
The six original cases and their native resize expectations remain.

Six additional `-fixed` cases hold the plate width, jaw width, guide spacing
and locator dimensions constant. They do not freeze an editable angle
behind the user's back. All original ribs, rounds, guide sections and
locator geometry stay in the model. The fixed base retains editable
dovetail clearance (0.35→0.4→0.35 mm), and the fixed assembly retains
the original travel edits. The fixed jaw has no resize edits. Independent
CadQuery calculations for the increased clearance predict base volumes
of 152679.32564614914 mm³ (original) and 152146.12318364534 mm³ (API).
The new control results are pending.

## Fixed-dimension control results

[Run 52964668246](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52964668246)
confirms all six linked-dimension refusals on both backends. Both original
and API fixed bases pass, including the clearance edits. The API fixed jaw
and complete printed pair also pass on both engines, including all travel
edits. The original fixed jaw and its assembly fail: SolidCraft's jaw
volume is 88064.135677 mm³ (0.782737 mm³ above the original target);
MitCAD refuses propagation to eight tangent edges. Reviewing the original
CBPF jaw shows it explicitly uses tangent_chain=True for these four upright
edges per key. The first CBF port omitted this option. The corrected port
now includes it, without changing any dimensions or expected values.
These previous failures therefore do not yet establish a CBF defect in
the original chamfer use case. The corrected route still needs a native run.

## Corrected tangent-chain result and reference rail

[Run 52970087208](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52970087208)
passes all six fixed-dimension controls on both SolidCraft and MitCAD.
The original jaw and printed assembly now pass after restoring the source
tangent-chain option. All six linked-dimension cases still fail on both
engines as described in CBF #77. No native resizing support is claimed.

The complete fixed assembly now includes the original 300 mm rail. Its
independent historical section has 59 vertices, area 446.7737 mm² and
volume 134032.11 mm³. Its world bounds are (0.25,-80,0) to
(184.45,220,10.5). The independent reconstruction confirms zero positive
material intersection among all three solids at -3, 0 and 20 mm travel
for both dovetail designs. The new native three-solid tests include 118
section probes outside the printed parts, one on each side of every
section edge. They are sampled geometry checks, not physical fit or
continuous-motion validation. [Targeted run 52978790703](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52978790703)
confirms both full three-solid fixed assemblies on both CAD engines, as well
as the six earlier fixed controls. All eight registered STEP comparisons pass.
The six linked-angle tests still fail on each engine under CBF #77. These
failures are not accepted limitations. The fixed controls do not establish
native resizing or physical fit.
