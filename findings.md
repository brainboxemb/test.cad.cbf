# Findings and decisions

Documented does not mean accepted. These labels do not change the raw CAD test result.

| ID | Finding | Classification | Decision | Current observation |
| --- | --- | --- | --- | --- |
| QF-001 | [Partially clipped merged pocket floor loses its edge reference](clipped_faces/x37-a-first-b/README.md) | design_limitation | documented | DOCUMENTED / OPEN |
| QF-002-MC | [A solid pattern count cannot follow a parameter](parameter_edits/solid-pattern-count/README.md) | not_implemented | documented | PASS |
| QF-002-SC | [A solid pattern count cannot follow a parameter](parameter_edits/solid-pattern-count/README.md) | not_implemented | documented | PASS |
| QF-003 | [Parameterized line-to-arc corner is refused](parameter_edits/arc-rounded-parameter/README.md) | design_limitation | documented | DOCUMENTED / OPEN |
| QF-004 | [Mirrored nested through-cut pattern is refused in MitCAD](through_patterns/mirrored-rows/README.md) | cbf_backend | documented | UNEXPECTED PASS |
| QF-004-ASYMMETRIC | [Mirrored nested through-cut pattern is refused in MitCAD](through_patterns/asymmetric-mirror/README.md) | cbf_backend | documented | UNEXPECTED PASS |
| QF-004-PLANE | [Mirrored nested through-cut pattern is refused in MitCAD](through_patterns/mirrored-rows-plane/README.md) | cbf_backend | documented | UNEXPECTED PASS |
| QF-004-SINGLE | [Mirrored nested through-cut pattern is refused in MitCAD](through_patterns/mirrored-rows-single/README.md) | cbf_backend | documented | UNEXPECTED PASS |
| QF-005 | [Grid object has no shape attribute after successive patterned cuts](composite_models/cross-drilled-manifold/README.md) | cbf_backend | documented | UNEXPECTED PASS |
| QF-005-B | [Nested feature pattern fails when selecting the bottom rims](feature_chains/nested-tooling-plate/README.md) | cbf_backend | documented | UNEXPECTED PASS |
| QF-005-ROW | [Nested feature pattern fails when selecting the bottom rims](feature_chains/nested-tooling-row-before/README.md) | cbf_backend | documented | UNEXPECTED PASS |
| QF-006 | [Explicit feature pattern of a hollow tool is refused](feature_chains/mounting-posts-explicit-tool/README.md) | design_limitation | documented | DOCUMENTED / OPEN |
| QF-007-ASSEMBLY | [MitCAD cannot repeat a drafted top-dovetail tool](acrylic_letter/top-assembly/README.md) | design_limitation | documented | DOCUMENTED / OPEN |
| QF-007-FRAME | [MitCAD cannot repeat a drafted top-dovetail tool](acrylic_letter/top-frame/README.md) | design_limitation | documented | DOCUMENTED / OPEN |
| QF-007-JAW | [MitCAD cannot repeat a drafted top-dovetail tool](acrylic_letter/top-jaw/README.md) | design_limitation | documented | DOCUMENTED / OPEN |
| QF-007-REOPEN | [MitCAD cannot repeat a drafted top-dovetail tool](acrylic_letter/top-assembly-reopen/README.md) | design_limitation | documented | DOCUMENTED / OPEN |
| QF-008-MITCAD | [Flex Bench Dog configuration duplicates a parameter](flex_bench_dog/flat-revolved/README.md) | cbf_core | documented | DOCUMENTED / OPEN |
| QF-008-SOLIDCRAFT | [Flex Bench Dog configuration duplicates a parameter](flex_bench_dog/flat-revolved/README.md) | cbf_core | documented | DOCUMENTED / OPEN |
| QF-009 | [MitCAD cannot fillet the root of a mirrored retaining lip](mft_rail/insert-mirrored/README.md) | cbf_backend | documented | UNEXPECTED PASS |
| QF-010-BASE-API | [Guide square diagonal ribs require a linked rotation angle](guide_rail_square/base-api/README.md) | cbf_core | documented | DOCUMENTED / OPEN |
| QF-010-BASE-API-SC | [Guide square diagonal ribs require a linked rotation angle](guide_rail_square/base-api/README.md) | cbf_core | documented | DOCUMENTED / OPEN |
| QF-010-BASE-ORIGINAL | [Guide square diagonal ribs require a linked rotation angle](guide_rail_square/base-original/README.md) | cbf_core | documented | DOCUMENTED / OPEN |
| QF-010-BASE-ORIGINAL-SC | [Guide square diagonal ribs require a linked rotation angle](guide_rail_square/base-original/README.md) | cbf_core | documented | DOCUMENTED / OPEN |
| QF-010-JAW-API | [Guide square diagonal ribs require a linked rotation angle](guide_rail_square/jaw-api/README.md) | cbf_core | documented | DOCUMENTED / OPEN |
| QF-010-JAW-API-SC | [Guide square diagonal ribs require a linked rotation angle](guide_rail_square/jaw-api/README.md) | cbf_core | documented | DOCUMENTED / OPEN |
| QF-010-JAW-ORIGINAL | [Guide square diagonal ribs require a linked rotation angle](guide_rail_square/jaw-original/README.md) | cbf_core | documented | DOCUMENTED / OPEN |
| QF-010-JAW-ORIGINAL-SC | [Guide square diagonal ribs require a linked rotation angle](guide_rail_square/jaw-original/README.md) | cbf_core | documented | DOCUMENTED / OPEN |
| QF-010-PRINTED-ASSEMBLY-API | [Guide square diagonal ribs require a linked rotation angle](guide_rail_square/printed-assembly-api/README.md) | cbf_core | documented | DOCUMENTED / OPEN |
| QF-010-PRINTED-ASSEMBLY-API-SC | [Guide square diagonal ribs require a linked rotation angle](guide_rail_square/printed-assembly-api/README.md) | cbf_core | documented | DOCUMENTED / OPEN |
| QF-010-PRINTED-ASSEMBLY-ORIGINAL | [Guide square diagonal ribs require a linked rotation angle](guide_rail_square/printed-assembly-original/README.md) | cbf_core | documented | DOCUMENTED / OPEN |
| QF-010-PRINTED-ASSEMBLY-ORIGINAL-SC | [Guide square diagonal ribs require a linked rotation angle](guide_rail_square/printed-assembly-original/README.md) | cbf_core | documented | DOCUMENTED / OPEN |
| QF-011 | [Native hole in the floor of a removed pocket is refused](upstream_regressions/pocket-floor-hole/README.md) | unclassified | documented | DOCUMENTED / OPEN |
| QF-012 | [Invariant front anchor is refused as a different configuration shape](upstream_regressions/configuration-anchor/README.md) | cbf_core | documented | PASS |
| QF-013-MC | [Standalone multi-profile extrusion returns a combined measurement](multi_region_extrusion/standalone/README.md) | unclassified | documented | DOCUMENTED / OPEN |
| QF-013-SC | [Standalone multi-profile extrusion returns a combined measurement](multi_region_extrusion/standalone/README.md) | unclassified | documented | DOCUMENTED / OPEN |
| QF-014-MC | [CBF refuses grouped mirror of the holed ear on its MitCAD backend](tutorial_brackets/inclined-clevis/README.md) | cbf_backend | documented | DOCUMENTED / OPEN |
| QF-015-MC | [Named planar extrusion face is not accepted for Hole](tutorial_brackets/counterbored-c/README.md) | not_implemented | documented | DOCUMENTED / OPEN |
| QF-015-SC | [Named planar extrusion face is not accepted for Hole](tutorial_brackets/counterbored-c/README.md) | not_implemented | documented | DOCUMENTED / OPEN |

## QF-001

Described by the developer and independently reproduced. Owner has not accepted the limitation; investigation or decision still open. Upstream issue #99: https://github.com/brainboxemb/lib.py.cad.cbf/issues/99.

Attribution: CBF SolidCraft adapter / CAD capability boundary; attribution provisional.

[Architecture source](https://github.com/brainboxemb/lib.py.cad.cbf/issues/99) · [Reproduction run](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52785800710)

## QF-002-SC

The original refusal was independently reproduced at cb2b15fa. The unchanged native count-edit scenario passed on cf8a06c2 and again in run 52829053636. Verified repaired for this case; keep the reproduction as a regression test. A later failure is unexpected, not a limitation accepted by the owner.

Attribution: CBF feature-pattern design, issue #60.

[Architecture source](https://github.com/brainboxemb/lib.py.cad.cbf/issues/60) · [Reproduction run](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52798186546)

Verified repaired at `cf8a06c22069c5db59d2be0baebc13f7e4fa4ea6` · [Verification run](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52828257301). Any recurrence remains a failure.

## QF-002-MC

The original refusal was independently reproduced at cb2b15fa. The unchanged native count-edit scenario passed on cf8a06c2 and again in run 52829053636. Verified repaired for this case; keep the reproduction as a regression test. A later failure is unexpected, not a limitation accepted by the owner.

Attribution: CBF feature-pattern design, issue #60.

[Architecture source](https://github.com/brainboxemb/lib.py.cad.cbf/issues/60) · [Reproduction run](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52798186546)

Verified repaired at `cf8a06c22069c5db59d2be0baebc13f7e4fa4ea6` · [Verification run](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52828257301). Any recurrence remains a failure.

## QF-003

Independent reproduction; the literal and solid-fillet controls passed. No owner decision to accept the limitation.

Attribution: CBF SolidCraft adapter; upstream #59, attribution provisional.

[Architecture source](https://github.com/brainboxemb/lib.py.cad.cbf/issues/59) · [Reproduction run](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52799131761)

## QF-004

Actual commands in published 379-case run show the reflected sketch at z=5 with x_axis=(-1,0,0), y_axis=(0,-1,0), so its normal is +Z. CBF then sends flip=False for a one-sided through cut, away from stock. The correct reflection across YZ retains the world Y direction. The native refusal is consistent with the transmitted geometry; no upstream CAD bug or accepted limitation is established. Upstream issue #98: https://github.com/brainboxemb/lib.py.cad.cbf/issues/98.

Attribution: CBF MitCAD sketch-frame lowering.

[Architecture source](https://github.com/brainboxemb/lib.py.cad.cbf/issues/98) · [Reproduction run](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52805571593)

## QF-005

Reproduced on cf8a06c2. The traceback terminates in cbf/backends/mitcad/names.py:89, _face, shape = made.shape. The lookup returned a Grid layout rather than a Made shape. This is a CBF Python exception while choosing edges, not a native CAD refusal. Exact face-name trigger still needs reduction. No owner acceptance. Upstream issue #88: https://github.com/brainboxemb/lib.py.cad.cbf/issues/88.

Attribution: CBF MitCAD face-name resolver.

[Architecture source](https://github.com/brainboxemb/lib.py.cad.cbf/issues/88) · [Reproduction run](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52827352581)

## QF-005-B

The actual native patterns contain the expected cut and chamfer features, then the subsequent edge resolver calls made.shape on a Grid in names.py:89. The same Python exception occurs on the cross-drilled manifold. Single-row and independently placed cut controls are added to identify whether nesting or subsequent finishing is required. No fix or acceptance. Upstream issue #88: https://github.com/brainboxemb/lib.py.cad.cbf/issues/88.

Attribution: CBF MitCAD face-name resolver; same traceback as QF-005.

[Architecture source](https://github.com/brainboxemb/lib.py.cad.cbf/issues/88) · [Reproduction run](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52829053636)

## QF-006

SolidCraft accepts the explicit compound tool. MitCAD refuses it before transmission; the fixed-count body-pattern shorthand and separate join/cut feature chain both pass. The documented native cause is not independently isolated here. This is not an owner acceptance.

Attribution: CBF MitCAD feature lowering; native combine limitation documented in PR #61.

[Architecture source](https://github.com/brainboxemb/lib.py.cad.cbf/blob/cf8a06c22069c5db59d2be0baebc13f7e4fa4ea6/docs/changes/60-count-of-a-solid.md) · [Reproduction run](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52829053636)

## QF-007-FRAME

CBF refuses the explicit repeated step before sending the translated model to MitCAD. _is_direct does not recognize Tilted, and _add_again requires direct native step IDs. Both independently placed loft controls pass all their original ratio/land edits. SolidCraft passes the original draft and count-edit route. This is a CBF planning restriction, not an independently proven MitCAD draft limitation. The direct loft feature alternative is tested separately; the original draft cases remain failing until repaired. Upstream issue #101: https://github.com/brainboxemb/lib.py.cad.cbf/issues/101.

Attribution: CBF MitCAD direct-feature planning.

[Architecture source](https://github.com/brainboxemb/lib.py.cad.cbf/issues/101) · [Reproduction run](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52932092613)

## QF-007-JAW

CBF refuses the explicit repeated step before sending the translated model to MitCAD. _is_direct does not recognize Tilted, and _add_again requires direct native step IDs. Both independently placed loft controls pass all their original ratio/land edits. SolidCraft passes the original draft and count-edit route. This is a CBF planning restriction, not an independently proven MitCAD draft limitation. The direct loft feature alternative is tested separately; the original draft cases remain failing until repaired. Upstream issue #101: https://github.com/brainboxemb/lib.py.cad.cbf/issues/101.

Attribution: CBF MitCAD direct-feature planning.

[Architecture source](https://github.com/brainboxemb/lib.py.cad.cbf/issues/101) · [Reproduction run](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52932092613)

## QF-007-ASSEMBLY

CBF refuses the explicit repeated step before sending the translated model to MitCAD. _is_direct does not recognize Tilted, and _add_again requires direct native step IDs. Both independently placed loft controls pass all their original ratio/land edits. SolidCraft passes the original draft and count-edit route. This is a CBF planning restriction, not an independently proven MitCAD draft limitation. The direct loft feature alternative is tested separately; the original draft cases remain failing until repaired. Upstream issue #101: https://github.com/brainboxemb/lib.py.cad.cbf/issues/101.

Attribution: CBF MitCAD direct-feature planning.

[Architecture source](https://github.com/brainboxemb/lib.py.cad.cbf/issues/101) · [Reproduction run](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52932092613)

## QF-007-REOPEN

CBF refuses the explicit repeated step before sending the translated model to MitCAD. _is_direct does not recognize Tilted, and _add_again requires direct native step IDs. Both independently placed loft controls pass all their original ratio/land edits. SolidCraft passes the original draft and count-edit route. This is a CBF planning restriction, not an independently proven MitCAD draft limitation. The direct loft feature alternative is tested separately; the original draft cases remain failing until repaired. Upstream issue #101: https://github.com/brainboxemb/lib.py.cad.cbf/issues/101.

Attribution: CBF MitCAD direct-feature planning.

[Architecture source](https://github.com/brainboxemb/lib.py.cad.cbf/issues/101) · [Reproduction run](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52932092613)

## QF-008-SOLIDCRAFT

Both CAD programs reject duplicate native parameter creation in the configuration route. A separate direct parameter control does not replace the original configuration case. Upstream issue #100: https://github.com/brainboxemb/lib.py.cad.cbf/issues/100.

Attribution: CBF configuration handling.

[Architecture source](https://github.com/brainboxemb/lib.py.cad.cbf/issues/100) · [Reproduction run](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52944963154)

## QF-008-MITCAD

Both CAD programs reject duplicate native parameter creation in the configuration route. A separate direct parameter control does not replace the original configuration case. Upstream issue #100: https://github.com/brainboxemb/lib.py.cad.cbf/issues/100.

Attribution: CBF configuration handling.

[Architecture source](https://github.com/brainboxemb/lib.py.cad.cbf/issues/100) · [Reproduction run](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52944963154)

## QF-009

The full mirrored insert passes on SolidCraft. The geometrically identical insert with explicitly reflected clip profiles passes on both engines, including all six parameter edits. MitCAD fails inside CBF edge selection on the mirrored route. Related to issue #88; the failing shape here is Flip rather than Grid. This is not acceptance of the failure.

Attribution: CBF MitCAD edge selection.

[Architecture source](https://github.com/brainboxemb/lib.py.cad.cbf/issues/88) · [Reproduction run](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52950240842)

## QF-010-BASE-ORIGINAL

The documented restriction prevents native resizing of the complete ribbed guide square. Fixed-dimension controls isolate the remaining geometry; the linked-dimension case remains failing.

Attribution: CBF rotation API.

[Architecture source](https://github.com/brainboxemb/lib.py.cad.cbf/issues/77) · [Reproduction run](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52962528472)

## QF-010-JAW-ORIGINAL

The documented restriction prevents native resizing of the complete ribbed guide square. Fixed-dimension controls isolate the remaining geometry; the linked-dimension case remains failing.

Attribution: CBF rotation API.

[Architecture source](https://github.com/brainboxemb/lib.py.cad.cbf/issues/77) · [Reproduction run](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52962528472)

## QF-010-PRINTED-ASSEMBLY-ORIGINAL

The documented restriction prevents native resizing of the complete ribbed guide square. Fixed-dimension controls isolate the remaining geometry; the linked-dimension case remains failing.

Attribution: CBF rotation API.

[Architecture source](https://github.com/brainboxemb/lib.py.cad.cbf/issues/77) · [Reproduction run](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52962528472)

## QF-010-BASE-API

The documented restriction prevents native resizing of the complete ribbed guide square. Fixed-dimension controls isolate the remaining geometry; the linked-dimension case remains failing.

Attribution: CBF rotation API.

[Architecture source](https://github.com/brainboxemb/lib.py.cad.cbf/issues/77) · [Reproduction run](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52962528472)

## QF-010-JAW-API

The documented restriction prevents native resizing of the complete ribbed guide square. Fixed-dimension controls isolate the remaining geometry; the linked-dimension case remains failing.

Attribution: CBF rotation API.

[Architecture source](https://github.com/brainboxemb/lib.py.cad.cbf/issues/77) · [Reproduction run](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52962528472)

## QF-010-PRINTED-ASSEMBLY-API

The documented restriction prevents native resizing of the complete ribbed guide square. Fixed-dimension controls isolate the remaining geometry; the linked-dimension case remains failing.

Attribution: CBF rotation API.

[Architecture source](https://github.com/brainboxemb/lib.py.cad.cbf/issues/77) · [Reproduction run](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52962528472)

## QF-010-BASE-ORIGINAL-SC

The documented restriction prevents native resizing of the complete ribbed guide square. Fixed-dimension controls isolate the remaining geometry; the linked-dimension case remains failing.

Attribution: CBF rotation API.

[Architecture source](https://github.com/brainboxemb/lib.py.cad.cbf/issues/77) · [Reproduction run](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52964668246)

## QF-010-JAW-ORIGINAL-SC

The documented restriction prevents native resizing of the complete ribbed guide square. Fixed-dimension controls isolate the remaining geometry; the linked-dimension case remains failing.

Attribution: CBF rotation API.

[Architecture source](https://github.com/brainboxemb/lib.py.cad.cbf/issues/77) · [Reproduction run](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52964668246)

## QF-010-PRINTED-ASSEMBLY-ORIGINAL-SC

The documented restriction prevents native resizing of the complete ribbed guide square. Fixed-dimension controls isolate the remaining geometry; the linked-dimension case remains failing.

Attribution: CBF rotation API.

[Architecture source](https://github.com/brainboxemb/lib.py.cad.cbf/issues/77) · [Reproduction run](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52964668246)

## QF-010-BASE-API-SC

The documented restriction prevents native resizing of the complete ribbed guide square. Fixed-dimension controls isolate the remaining geometry; the linked-dimension case remains failing.

Attribution: CBF rotation API.

[Architecture source](https://github.com/brainboxemb/lib.py.cad.cbf/issues/77) · [Reproduction run](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52964668246)

## QF-010-JAW-API-SC

The documented restriction prevents native resizing of the complete ribbed guide square. Fixed-dimension controls isolate the remaining geometry; the linked-dimension case remains failing.

Attribution: CBF rotation API.

[Architecture source](https://github.com/brainboxemb/lib.py.cad.cbf/issues/77) · [Reproduction run](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52964668246)

## QF-010-PRINTED-ASSEMBLY-API-SC

The documented restriction prevents native resizing of the complete ribbed guide square. Fixed-dimension controls isolate the remaining geometry; the linked-dimension case remains failing.

Attribution: CBF rotation API.

[Architecture source](https://github.com/brainboxemb/lib.py.cad.cbf/issues/77) · [Reproduction run](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52964668246)

## QF-004-PLANE

Same MitCAD through-cut refusal at the pinned revision; the asymmetric opening or separate-placement control distinguishes direction and in-plane orientation. CBF #98 tracks the user-visible problem. No acceptance.

Attribution: CBF MitCAD sketch-frame lowering.

[Architecture source](https://github.com/brainboxemb/lib.py.cad.cbf/issues/98) · [Reproduction run](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52978660973)

## QF-004-SINGLE

Same MitCAD through-cut refusal at the pinned revision; the asymmetric opening or separate-placement control distinguishes direction and in-plane orientation. CBF #98 tracks the user-visible problem. No acceptance.

Attribution: CBF MitCAD sketch-frame lowering.

[Architecture source](https://github.com/brainboxemb/lib.py.cad.cbf/issues/98) · [Reproduction run](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52978660973)

## QF-004-ASYMMETRIC

Same MitCAD through-cut refusal at the pinned revision; the asymmetric opening or separate-placement control distinguishes direction and in-plane orientation. CBF #98 tracks the user-visible problem. No acceptance.

Attribution: CBF MitCAD sketch-frame lowering.

[Architecture source](https://github.com/brainboxemb/lib.py.cad.cbf/issues/98) · [Reproduction run](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52978660973)

## QF-005-ROW

Single linear row with finish before repetition reproduces the Grid.shape exception; finish-after and explicit controls pass. Linked to CBF #88; no acceptance.

Attribution: CBF MitCAD face-name resolver; same traceback as QF-005.

[Architecture source](https://github.com/brainboxemb/lib.py.cad.cbf/issues/88) · [Reproduction run](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52978660973)

## QF-011

The original API example passes SolidCraft. The outer-face control passes both CAD engines with the unchanged 2467.725666 mm³ target. The precise direction or engine cause has not been independently isolated. No acceptance.

Attribution: CBF issue #90.

[Architecture source](https://github.com/brainboxemb/lib.py.cad.cbf/issues/90) · [Reproduction run](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52988451631)

## QF-012

The original model passes SolidCraft through both Small/Medium cycles. The direct parameter control passes MitCAD and SolidCraft; the front remains y=2.3. Upstream attributes the refusal to numerical comparison; no source fix was made here. No acceptance. Verified repaired in v0.3.1: both Small/Medium cycles pass in MitCAD; the original/control and return-to-start STEP comparisons have zero material difference. Retain the regression test. A recurrence is a failure.

Attribution: CBF issue #97.

[Architecture source](https://github.com/brainboxemb/lib.py.cad.cbf/issues/97) · [Reproduction run](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52988451631)

Verified repaired at `9d4be4a14e9d6f5f99833fddf36f72affd044254` · [Verification run](https://github.com/brainboxemb/test.cad.cbf/actions/runs/53120340558). Any recurrence remains a failure.

## QF-013-SC

Independent STEP checks confirm three solids, correct total volume, bounds and local material at every state. Only the measurement count differs. Clarify whether the existing API measures bodies or individual solids. No modeling defect, acceptance or new reporting requirement is implied. Recheck v0.4.0.

Attribution: CBF measurement API, issue #121.

[Architecture source](https://github.com/brainboxemb/lib.py.cad.cbf/issues/121) · [Reproduction run](https://github.com/brainboxemb/test.cad.cbf/actions/runs/53183207326)

## QF-013-MC

Independent STEP checks confirm three solids, correct total volume, bounds and local material at every state. Only the measurement count differs. Clarify whether the existing API measures bodies or individual solids. No modeling defect, acceptance or new reporting requirement is implied. Recheck v0.4.0.

Attribution: CBF measurement API, issue #121.

[Architecture source](https://github.com/brainboxemb/lib.py.cad.cbf/issues/121) · [Reproduction run](https://github.com/brainboxemb/test.cad.cbf/actions/runs/53183207326)

## QF-014-MC

CBF v0.4.0 raises NotSupportedError in the translator, before issuing the native mirror command. CBF's shared drawing planner deliberately makes a hole as a separate solid cut rather than selecting an inner-loop profile. Its MitCAD backend cannot replay the resulting step as a native feature. CBF's own native probe PROBE-MIRROR-06 demonstrates that MitCAD 0.98.0 refuses mirroring a Combine, but does not test a single native extrusion of an annular profile joined directly to a receiver. Independent native MitCAD 0.98.0 run 53270027085 selected the annular region of two concentric circles, joined it to the plate in one extrusion and mirrored that extrusion successfully, with one body and the expected volumes 33036.725576 and 34073.451151 mm³. This confirms native support for the simpler operation. The original CBF translator refusal is attributable to CBF's chosen construction; native support for all details of the full clevis is not yet demonstrated. The original passes SolidCraft and the separate pin-cut control passes both backends (run 53269167386). Not accepted; CBF issue #124 remains open.

Attribution: CBF, issue #124.

[Architecture source](https://github.com/brainboxemb/lib.py.cad.cbf/issues/124) · [Reproduction run](https://github.com/brainboxemb/test.cad.cbf/actions/runs/53267976313)

## QF-015-SC

The named-face API documents selection for edge operations, not a local frame for drilling. The original tutorial remains a visible failing case. Separate cutting-sketch control verifies the target geometry. No acceptance.

Attribution: CBF Hole placement, issue #122.

[Architecture source](https://github.com/brainboxemb/lib.py.cad.cbf/issues/122) · [Reproduction run](https://github.com/brainboxemb/test.cad.cbf/actions/runs/53267976313)

## QF-015-MC

The named-face API documents selection for edge operations, not a local frame for drilling. The original tutorial remains a visible failing case. Separate cutting-sketch control verifies the target geometry. No acceptance.

Attribution: CBF Hole placement, issue #122.

[Architecture source](https://github.com/brainboxemb/lib.py.cad.cbf/issues/122) · [Reproduction run](https://github.com/brainboxemb/test.cad.cbf/actions/runs/53267976313)

## Unclassified observations

| Case | Backend | Result | Source |
| --- | --- | --- | --- |
| [corner_bracket/chamfer](corner_bracket/chamfer/README.md) | mitcad | FAIL | [Upstream](https://github.com/brainboxemb/catalog.cad.cbpf/blob/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/components/corner_bracket/cbpf/corner_bracket.py) |
| [corner_bracket/chamfer](corner_bracket/chamfer/README.md) | solidcraft | FAIL | [Upstream](https://github.com/brainboxemb/catalog.cad.cbpf/blob/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/components/corner_bracket/cbpf/corner_bracket.py) |
| [corner_bracket/chamfer-diameters](corner_bracket/chamfer-diameters/README.md) | mitcad | FAIL | [Upstream](https://github.com/brainboxemb/catalog.cad.cbpf/blob/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/components/corner_bracket/cbpf/corner_bracket.py) |
| [corner_bracket/chamfer-diameters](corner_bracket/chamfer-diameters/README.md) | solidcraft | FAIL | [Upstream](https://github.com/brainboxemb/catalog.cad.cbpf/blob/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/components/corner_bracket/cbpf/corner_bracket.py) |
| [corner_bracket/chamfer-selective-relief](corner_bracket/chamfer-selective-relief/README.md) | mitcad | FAIL | [Upstream](https://github.com/brainboxemb/catalog.cad.cbpf/blob/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/components/corner_bracket/cbpf/corner_bracket.py) |
| [corner_bracket/chamfer-selective-relief](corner_bracket/chamfer-selective-relief/README.md) | solidcraft | FAIL | [Upstream](https://github.com/brainboxemb/catalog.cad.cbpf/blob/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/components/corner_bracket/cbpf/corner_bracket.py) |
| [corner_bracket/sharp](corner_bracket/sharp/README.md) | mitcad | FAIL | [Upstream](https://github.com/brainboxemb/catalog.cad.cbpf/blob/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/components/corner_bracket/cbpf/corner_bracket.py) |
| [corner_bracket/sharp](corner_bracket/sharp/README.md) | solidcraft | FAIL | [Upstream](https://github.com/brainboxemb/catalog.cad.cbpf/blob/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/components/corner_bracket/cbpf/corner_bracket.py) |
| [corner_bracket/sharp-diameters](corner_bracket/sharp-diameters/README.md) | mitcad | FAIL | [Upstream](https://github.com/brainboxemb/catalog.cad.cbpf/blob/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/components/corner_bracket/cbpf/corner_bracket.py) |
| [corner_bracket/sharp-diameters](corner_bracket/sharp-diameters/README.md) | solidcraft | FAIL | [Upstream](https://github.com/brainboxemb/catalog.cad.cbpf/blob/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/components/corner_bracket/cbpf/corner_bracket.py) |
| [corner_bracket/sharp-selective-relief](corner_bracket/sharp-selective-relief/README.md) | mitcad | FAIL | [Upstream](https://github.com/brainboxemb/catalog.cad.cbpf/blob/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/components/corner_bracket/cbpf/corner_bracket.py) |
| [corner_bracket/sharp-selective-relief](corner_bracket/sharp-selective-relief/README.md) | solidcraft | FAIL | [Upstream](https://github.com/brainboxemb/catalog.cad.cbpf/blob/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/components/corner_bracket/cbpf/corner_bracket.py) |
| [parameter_edits/circular-sketch-eight](parameter_edits/circular-sketch-eight/README.md) | solidcraft | FAIL | [Upstream](https://github.com/brainboxemb/lib.py.cad.cbf/issues/80) |
| [parameter_edits/circular-sketch-six](parameter_edits/circular-sketch-six/README.md) | solidcraft | FAIL | [Upstream](https://github.com/brainboxemb/lib.py.cad.cbf/issues/80) |
| [parameter_edits/configuration-rounded-corner](parameter_edits/configuration-rounded-corner/README.md) | solidcraft | FAIL | [Upstream](https://github.com/brainboxemb/lib.py.cad.cbf/issues/58) |
| [parameter_edits/ellipse-major-crosses](parameter_edits/ellipse-major-crosses/README.md) | mitcad | FAIL | [Upstream](https://github.com/brainboxemb/lib.py.cad.cbf/issues/81) |
| [parameter_edits/ellipse-major-crosses](parameter_edits/ellipse-major-crosses/README.md) | solidcraft | FAIL | [Upstream](https://github.com/brainboxemb/lib.py.cad.cbf/issues/81) |
| [parameter_edits/ellipse-minor-crosses](parameter_edits/ellipse-minor-crosses/README.md) | mitcad | FAIL | [Upstream](https://github.com/brainboxemb/lib.py.cad.cbf/issues/81) |
| [parameter_edits/ellipse-minor-crosses](parameter_edits/ellipse-minor-crosses/README.md) | solidcraft | FAIL | [Upstream](https://github.com/brainboxemb/lib.py.cad.cbf/issues/81) |
