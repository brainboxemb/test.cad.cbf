# Qualification findings

## QF-001 — Partially clipped merged pocket floor loses its edge reference

**Status:** DOCUMENTED / OPEN. Provisional classification: design limitation of the CBF SolidCraft adapter. Reproduced in SolidCraft; MitCAD passes. The repository owner has not accepted this limitation or decided against a fix. No CBF fix or relaxed expectation has been applied.

| Item | Value |
| --- | --- |
| CBF commit | `cb2b15fa9f773b11454d6a43e35eeae9f8c9cacc` |
| Suite commit | `d5f849da5d5b9fccd8b3d147dd69f5bcf433f49a` |
| CAD image | v0.3.20 |
| Case | `clipped_faces/x37-a-first-b` |
| Evidence | [Qualification run 52785800710](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52785800710) |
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
The failure remains a normal qualification failure. No skip or xfail is used.

Creating a CBF issue through the connected GitHub integration returned HTTP 403.
This page preserves the reproduction and evidence until an upstream issue can
be filed.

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
The next qualification determines whether the original SolidCraft discrepancy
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

## Nested through-cut qualification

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
