# Verification findings

## QF-001 — Partially clipped merged pocket floor loses its edge reference

**Status:** DOCUMENTED / OPEN. Provisional classification: design limitation of the CBF SolidCraft adapter. Reproduced in SolidCraft; MitCAD passes. The repository owner has not accepted this limitation or decided against a fix. No CBF fix or relaxed expectation has been applied.

| Item | Value |
| --- | --- |
| CBF commit | `cb2b15fa9f773b11454d6a43e35eeae9f8c9cacc` |
| Suite commit | `d5f849da5d5b9fccd8b3d147dd69f5bcf433f49a` |
| CAD image | v0.3.20 |
| Case | `clipped_faces/x37-a-first-b` |
| Evidence | [Verification run 52785800710](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52785800710) |
| SolidCraft | 321 passed, 1 failed |
| MitCAD | 322 passed, 0 failed |

### Reproduction

```python
from cbf import Box, Edges

plate = Box(60,40,10)
a = Box(20,20,4).move(x=20,z=4)
b = Box(20,20,4).move(x=37,y=15,z=4)
part = plate - a - b
model = part.chamfer(1,Edges.between(b.bottom,a.left))
```

The two pocket floors at z=2 merge. The second pocket is partly outside the stock,
but a strip of its floor (x=27..30, y=10..20) survives and is connected to the
first floor. Both source floor references should identify the same concave edge
along a.left (CBF EDGE-05 / ARCH-EDGE-01).

Expected volume: 22,720 mm³ (24,000 - 3 × (400 + 30) + 10).
Expected bounds: (-30,-20,-5)..(30,20,5).
The chamfer adds material at (10.1,0,2.1), but not at (10.8,0,2.8).

### Actual

SolidCraft refuses the selected edge:

```text
InvalidModelError: No edge found for Edges.between(Box.bottom, Box.left).
```

MitCAD passes the same case, including independent STEP volume and material
checks. The other 15 cases in this family pass in both programs, including
the equivalent selection via a.bottom and the reverse operand order.

The result is consistent with the documented single-point tracking limitation in
SolidCraft's merged-face tracker; the exact internal cause has not been proven.
The failure remains a normal verification failure. No skip or xfail is used.

Creating a CBF issue through the connected GitHub integration returned HTTP 403.
This preserved the reproduction until the upstream issue could be filed. It is now tracked in [CBF #99](https://github.com/brainboxemb/lib.py.cad.cbf/issues/99).

### Initial suite corrections (not CBF defects)

Run 52783832692 identified two incorrect empty-operand expectations, six
incorrect rotation-origin expectations, and a MitCAD installation problem
caused by the missing git executable in its container. The corrected 178-case
suite passed both programs. The expanded 250-case suite also passed both
programs in [run 52784761177](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52784761177).

## Upstream issues independently observed in the first native-edit run

[Run 52798186546](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52798186546),
CBF cb2b15fa, suite edc34617: 330/339 SolidCraft, 336/339 MitCAD. Both used one
CAD session and no recovery attempts. QF-001 remains open.

| Upstream issue | Observation | Attribution / decision |
| --- | --- | --- |
| [#57](https://github.com/brainboxemb/lib.py.cad.cbf/issues/57) | SolidCraft radius 10 to 5: native and STEP volume 27115.835 instead of 31785.398; bounds and material also wrong. Reproduced on aligned rectangle, rotated rectangle and outline. MitCAD passed. | Upstream attributes to CBF adapter point fixing; not independently isolated. Not accepted. |
| [#60](https://github.com/brainboxemb/lib.py.cad.cbf/issues/60) | Both refuse a parameter-driven solid pattern count before building. | Documented missing CBF functionality, QF-002-SC/MC; not accepted as a design limitation. |
| [#80](https://github.com/brainboxemb/lib.py.cad.cbf/issues/80) | SolidCraft radius 20 to 35: 6 / 8 wrong local probes for the six / eight hole cases; volumes match. MitCAD passed. | Wrong geometry after native edit; exact cause not established here. |
| [#81](https://github.com/brainboxemb/lib.py.cad.cbf/issues/81) | MitCAD: axis 40 to 10 produces 392.699 instead of 785.398 mm³; minor axis 20 to 60 produces 6283.185 instead of 9424.778. SolidCraft failed earlier on the initial STEP check (3169.358 vs 3141.593 mm³, native volume passed). | Separate initial STEP discrepancy from native edit failure; subsequent run continues edits after initial mismatch. |

The first run also passed all seven geometry cases for native-history review on
both programs. That does not prove a feature pattern is present. The review
reports command choices separately. No upstream fix, workaround or acceptance
was applied. The #58 and #59 reproductions and controls were added afterwards.

## Expanded native-edit run

[Run 52799131761](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52799131761), suite d5a3fd0b:
SolidCraft 334/346, MitCAD 343/346. The additional reproductions confirm:

| Issue | Independent observation | Classification for review |
| --- | --- | --- |
| [#58](https://github.com/brainboxemb/lib.py.cad.cbf/issues/58) | SolidCraft Medium after Small: 6376.515 rather than 9093.939 mm³; two material probes also wrong. Solid fillet control passes. | Upstream attributes to the CAD sketch solver; native isolation still needed, not accepted. |
| [#59](https://github.com/brainboxemb/lib.py.cad.cbf/issues/59) | SolidCraft refuses the parameterized corner; literal and solid-fillet controls pass. MitCAD passes all three. | Documented adapter limitation, QF-003, not accepted. |
| [#57](https://github.com/brainboxemb/lib.py.cad.cbf/issues/57) | Additional concave outline fails when radius changes from 3 to 1 (2605.811 instead of 2501.073 mm³). | CBF adapter suspected; upstream diagnosis not independently isolated. |
| [#82](https://github.com/brainboxemb/lib.py.cad.cbf/issues/82) / [#60](https://github.com/brainboxemb/lib.py.cad.cbf/issues/60) | Geometry passes for all history models; both translators repeat bodies for ordinary cuts/joins and mirror, while the through-cut control uses feature patterns. | Command-plan review, not a geometric defect or an owner decision. |

### Ellipse STEP volume investigation

The original independent validator used fixed-order OpenCascade integration.
In a separate local experiment (OCP 7.9.3.1), an exact elliptical prism with a
volume of 3141.592654 mm³ was converted to rational NURBS and round-tripped
through STEP. Fixed-order integration read 3168.658705 mm³, while adaptive
integration at 1e-10 read 3141.592686 mm³. That reproduces the type of discrepancy
without CBF or either CAD program. It is evidence of a validator weakness, not
proof that the original SolidCraft STEP has correct geometry. The suite now
uses adaptive integration for every solid, retains the fixed-order result,
and adds a synthetic NURBS regression. All original tolerances remain unchanged.
The next verification determines whether the original SolidCraft discrepancy
remains and whether its ellipse parameter edits actually change geometry.

## 358-case run and ellipse verification

[Run 52800476103](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52800476103):
SolidCraft 346/358, MitCAD 355/358. All 12 added primitive/finish/placement
parameter scenarios passed on both backends. Both sessions started once, with
no recovery attempts (147.487 s SolidCraft; 56.406 s MitCAD).

Adaptive integration removed the original baseline STEP volume discrepancy in
SolidCraft. The actual parameter-edit fault is still present in both programs:
a 10 x 20 mm ellipse becomes a 10 x 10 mm circle, and a 40 x 60 mm ellipse
becomes a 40 x 40 mm circle. Native and STEP measurements agree. This confirms
issue #81 independently; the shared native ellipse parameter convention is
suspected, but attribution requires a direct engine experiment. The validator
correction was not a workaround for the geometry defect.

## Nested through-cut verification

[Run 52802617943](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52802617943):
SolidCraft 360/372, MitCAD 368/372. Both CAD sessions started once, no recovery
attempts (138.512 s and 46.816 s). Thirteen of the fourteen added scenarios passed
both backends. MitCAD refuses through_patterns/mirrored-rows with the message
"This extrude with through_all=True does not cut anything away." SolidCraft
passes the same model. All twelve locations are distinct and inside the stock;
inspect the actual commands and compare a separately placed pattern before
assigning the cause. The finding is unclassified and open, not accepted.

## Catalog-inspired models and grouped reporting

[Run 52805571593](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52805571593):
SolidCraft 367/379, MitCAD 375/379. All seven practical composite models passed
both backends. Fifteen infrastructure tests and report generation passed.
One CAD session each, no recovery attempts (130.966 s / 47.388 s).
The 379-case suite was merged for publication without accepting any defects.
The next practical models include a parameterized rail seam support, a
windowed corner frame, intersecting fluid passages and a handed rail assembly.

## Native evidence for the mirrored cut and workshop models

[Run 52827352581](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52827352581), old CBF cb2b15fa:
SolidCraft 373/387, MitCAD 379/387. Both used one CAD session. The new corner
support and asymmetric linked rail assembly passed both engines. The original
mirrored through-cut, single row and free-plane controls were refused in MitCAD;
the independently placed cuts and finite-body mirror controls passed.

### QF-004: wrong reflected sketch frame and through direction

The actual commands from the [published main run](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52826595479)
are in [the MitCAD log](https://github.com/brainboxemb/test.cad.cbf/blob/5b512d4a277605d25b99d8c3643c72f334364a96/through_patterns/mirrored-rows/mitcad/commands.txt).
The first six cuts succeed. F14 is the first reflected sketch. The table shows
its world frame and the requested direction of its cut, F15.

| | First cut | First reflected cut |
| --- | --- | --- |
| Sketch origin | (0,0,5) | (0,0,5) |
| Native X axis | (+1,0,0) | (-1,0,0) |
| Native Y axis | (0,+1,0) | (0,-1,0) |
| Cross product | +Z | +Z |
| flip | true | false |
| Cut direction | -Z, into plate | +Z, away from plate |

MitCAD returns "there are no bodies in the extrude direction". The local point
(-28,-14) also maps to (28,14) instead of (28,-14). The symmetric two-row test
cannot distinguish that second error by final hole positions alone; the
single-row control removes that symmetry. SolidCraft sends (-X,+Y) and positive
extrusion along the resulting -Z normal, which cuts correctly. In the pinned
CBF source, mitcad/following.py constructs Y as cross(Z,X) without preserving
the reflected drawing's Y direction, but sketches.py chooses the extent sign
from the original reflected frame. The outgoing arguments establish a CBF
MitCAD-adapter inconsistency; a native CAD bug is not established.

### QF-005 and independent-verifier corrections

The manifold was refused in MitCAD with Python AttributeError: 'Grid' object
has no attribute 'shape'. No traceback was retained by the old harness. Capture
it for unexpected Python exceptions in subsequent runs. SolidCraft built the
manifold and matched volume and bounds, but two probes were exactly on the
counterbore floor (z=10); they are now independently tested on both sides of
that floor. The seam-support verifier extended the foot's left-top bevel half
plane into the upper wall; this incorrectly classified two probes as outside.
That half-plane is restricted to the foot. The models and acceptance tolerances
are unchanged; these are verifier corrections, not CBF findings.

### Next upstream revision

CBF cf8a06c2 (PR #61) changes the native pattern strategy and rounded rectangles.
The suite now pins that exact revision. Earlier raw results remain available at
their original revision. The upstream PR closes #57–60 but explicitly leaves
#58 and #59 as limitations; that does not count as acceptance by the test owner.
Rerun the same models rather than assuming the reported fixes work. The original
capability inventory remains revision-marked until it is reviewed.

### QF-005 confirmed on cf8a06c2

[Run 52828257301](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52828257301)
retains the Python traceback. The call chain is MitCAD builder -> choose_edges
-> _look_at -> sides_of -> faces_of -> _face. At mitcad/names.py:89, CBF calls
made.shape on a Grid. The resolver's dictionary explicitly contains both Made
objects and Layout objects; a layout entry reached the branch expecting a
shape. This confirms a CBF adapter defect rather than an engine refusal.
The exact native face-name sequence still needs a smaller reproduction.
The corrected seam-support oracle passed on MitCAD in this run. The old
solid-pattern-count case also passed (QF-002-MC needs review as a resolved
finding). The six MitCAD failures are the manifold exception, both ellipse
edits, and three mirrored through-cut controls.

## Explicit feature chains: independent 394-case verification

[Run 52829053636](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52829053636)
with CBF cf8a06c2: SolidCraft 387/394, MitCAD 386/394. Both programs started
once, no recovery attempts (143.772 s and 48.458 s). The edited flange and
heatsink passed volume, bounds, local material, and actual native feature
reference checks. The flange sent Cut 1/Cut 2/Chamfer 1 in SolidCraft and
F6/F7/F8 in MitCAD; the heatsink sent two join/fillet features in both.
The nested tooling plate failed after pattern creation on MitCAD with the same
names.py:89 Grid.shape exception as the manifold, now recorded as QF-005-B.
The explicit hollow-tool pattern refusal is QF-006, a documented limitation,
not an accepted one. Its shorthand and separately named join/cut controls pass.
QF-002-SC/MC are verified repaired at cf8a06c2; their original failures and
reproduction runs remain recorded. Their tests run normally, including
any recurrence. No CBF fixes were applied in this repository.

## Next diagnostic and comparison run

The new controls retain the original independent geometric expectations.
The asymmetric mirrored L profile tests in-plane orientation directly; the
single-row tooling plate removes nesting and separates finish-before/after
patterns. Freshly built explicit six-hole flange and four-row heatsink provide
independent construction paths for comparison against native edits. The
separate whole-shape check uses both directional STEP material differences,
not just volumes or a finite set of points. It does not prove equal history.
The next run pins ce65d555, which adds the upstream list-files feature without
changes to CAD lowering since cf8a06c2. The comparison results are pending.

## 403-case diagnostic run

[Run 52833040887](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52833040887),
CBF ce65d555: SolidCraft 396/403, MitCAD 393/403, 21 infrastructure tests
passed. Single-row finish-before repetition reproduces QF-005 without nested
patterns; separate cuts and finishing after repetition pass. The asymmetric
L mirror fails on MitCAD while its explicit control passes. Both programs
start once. Four whole-shape comparisons are blocked by missing exports;
the other 18 comparisons completed within tolerance. The diagnostic suite was
merged in PR #10. No unresolved limitation was accepted.

## Actual CBPF Corner Bracket

The user-selected catalog part is now a separate test family, with the original
three variant targets, four revolved seats, broad-face bevels, print relief,
and original cumulative parameter expectations. CBF's lack of direct
selection of a specific finishing operation's new faces (#78) is a material
porting difference. Naming the bevels in the profile is an attempted alternate
route, not a verified replacement for the original native history. The native
profile and seat stages are diagnostic only. Both full R4 routes must meet
the original volume and compare against the production STEP; results pending.

## Original catalog Corner Bracket

[Run 52838336808](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52838336808),
CBF ce65d555: SolidCraft 400/409; MitCAD 397/409. Both complete R4 routes passed
and had zero directional material differences against the unchanged CBPF
production reference, on both backends. Nine cumulative edits of the native
R4 route passed, as did the separate native profile and revolved-seat stages.
The sharp and chamfer alternatives were built but their volumes differed from
the original accepted values; do not mark these variants verified. See the
family README for exact discrepancies and the print-relief selection hypothesis.
The next run expands the three variants to all original 41 edits, tests native
reopen of direct-diameter states, and compares a more selective relief route.
No source changes to CBF or acceptance of any limitation.

## Expanded Corner Bracket tests

[Run 52843651597](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52843651597):
SolidCraft 400/414, MitCAD 398/414; 24 infrastructure tests passed. Both R4
routes pass all twelve cumulative native edits on both engines. MitCAD also
passes nominal and edited native-file reopen for the R4 diameter test. The
SolidCraft reopen helper used an unsupported command (file.open); the engine
reports doc.open instead. This is a test adapter defect, not a CBF defect.
Both selective-relief variants now have identical volumes across engines,
with 1.509881 mm³ excess compared with each original target. The missing
specific generated-face selection remains under investigation (#78).

## All three Acrylic Letter Clamp assemblies

[Run 52932092613](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52932092613):
SolidCraft 418/431, MitCAD 411/431; 28 infrastructure tests passed. All
17 acrylic cases pass on SolidCraft. MitCAD passes 13/17, including the
complete side and vertical assemblies, all their original parameter edits,
and their two native file tests. Both separate fixed-count top loft controls
pass all ratio/land edits. The original top-frame, top-jaw, top-assembly and
top-assembly-reopen are refused in MitCAD before CAD transmission (QF-007).
The planner's _is_direct accepts Placed but not Tilted; _add_step then cannot
supply native repeatable feature IDs. This is not a measured native-engine
refusal of draft itself. The four failures retain their original expectations.
New alternatives use direct loft cuts and joins with count-dependent feature
patterns, plus a fixed-count complete loft assembly as a control.
The original native draft route stays in the suite.

## Flex Bench Dog configuration and slot roof

[Run 52944963154](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52944963154)
passes four of five new models on both engines. Both rounded cutter and
rounded cut edge routes, and the true semicircular slot mouth, match the
independent geometry through all specified parameter changes. The native
configuration case fails on both engines before measuring: the command
stream tries to add slot_corner_radius_mm twice. Direct parameter edits of
a revolved stem are tested separately in the flat and arched variants.
This is not acceptance of the configuration-table failure.

## MFT rail corner insert — mirrored lip root

[Run 52950240842](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52950240842):
the original mirrored insert passes SolidCraft and fails MitCAD before
geometry verification with `AttributeError: 'Flip' object has no attribute
'shape'`. The otherwise identical model with explicit reflected clip
profiles passes on both engines, as do the sharp diagnostic and all four
full brackets. The failure is recorded as QF-009 (related to CBF #88).
The original mirror route remains a regression case. The completed models
are not simplified to avoid the error. All 20 available local whole-shape
comparisons show zero directional material difference; two MitCAD
comparisons are blocked by the missing mirror export.

## Guide Rail Square — linked rotation of reinforcing ribs

The full original square and Dovetail alternative calculate the angle of
the two diagonal ribs from the plate width and rib span. CBF refuses the
linked angle before CAD generation in all six MitCAD scenarios in
[run 52962528472](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52962528472).
This reproduces the documented API restriction in CBF #77 in an actual
catalog model. The fixed plate-dimension controls retain the original
geometry and isolate the other CAD operations. They do not replace the
native resizing cases or resolve the linked rotation limitation.

The subsequent [run 52964668246](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52964668246)
confirms the linked angle restriction on SolidCraft as well. The original
fixed jaw's selective end chamfer was initially ported without the
catalog's tangent-chain option. This is corrected in the model before
drawing a conclusion about that particular edge operation. The fixed API
pair and both fixed bases passed both engines.

The corrected tangent-chain route in [run 52970087208](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52970087208)
passes all six fixed-dimension cases on both engines. The only six remaining
guide-square failures per engine are linked rotation refusals under #77.

## Split Clamp Block (CBF eb07861c)

[Focused run 53302109381](https://github.com/brainboxemb/test.cad.cbf/actions/runs/53302109381) records two distinct findings. The original variable-count model is refused by CBF on both backends; [issue #125](https://github.com/brainboxemb/lib.py.cad.cbf/issues/125) tracks the desired behavior. The separate fixed-three-rib control builds and executes all nine dimension edits and restorations on both backends, but the independent volume checks fail by about 0.063–0.077 mm³. This is recorded without assigning an unproved CAD defect or accepting the discrepancy ([catalog #694](https://github.com/brainboxemb/catalog.cad.cbpf/issues/694)). Keep all raw failures visible.
