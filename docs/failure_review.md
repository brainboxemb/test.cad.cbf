# Failure review — 2026-12-31

Baseline: [full run 52978660973](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52978660973), CBF `912e4666`,
test suite `beaac27a`, CAD container v0.3.20. Both engines ran all 480
registered scenarios. SolidCraft passed 466; MitCAD passed 458. The
following table accounts for all 36 failing backend/case pairs. Counts
refer to executions, not to the number of distinct software defects.

| Cases | SC | MC | Evidence and next decision |
| --- | ---: | ---: | --- |
| Six sharp/chamfer Corner Bracket variants | 6 | 6 | [#78](https://github.com/brainboxemb/lib.py.cad.cbf/issues/78); port has excess material, not proven CBF defect. |
| Clipped merged pocket floor | 1 | 0 | [#99](https://github.com/brainboxemb/lib.py.cad.cbf/issues/99); alternate source face passes. |
| Circular sketch pattern edits (six/eight holes) | 2 | 0 | [#80](https://github.com/brainboxemb/lib.py.cad.cbf/issues/80); wrong locations after edits, volume unchanged. |
| Configuration rounded sketch corner | 1 | 0 | [#58](https://github.com/brainboxemb/lib.py.cad.cbf/issues/58); Medium after Small has volume 6376.515 instead of 9093.939 mm³. Upstream issue is closed as a limitation, not accepted here. |
| Parameterized line-to-arc corner | 1 | 0 | [#59](https://github.com/brainboxemb/lib.py.cad.cbf/issues/59); documented refusal, not accepted here. |
| Both ellipse-axis crossing tests | 2 | 2 | [#81](https://github.com/brainboxemb/lib.py.cad.cbf/issues/81); 10 × 20 becomes 10 × 10; 40 × 60 becomes 40 × 40. Native and STEP measurements agree. |
| Asymmetric mirror, nested mirrored rows, single row, free plane | 0 | 4 | [#98](https://github.com/brainboxemb/lib.py.cad.cbf/issues/98); same native through-cut refusal, explicit/finite alternatives pass. |
| Cross-drilled manifold, nested tooling plate, single tooling row and mirrored rail insert | 0 | 4 | [#88](https://github.com/brainboxemb/lib.py.cad.cbf/issues/88); Grid or Flip face selection error. The single-row control isolates failure without nesting. |
| Explicit hollow tool pattern | 0 | 1 | [#60](https://github.com/brainboxemb/lib.py.cad.cbf/issues/60) documents compound-tool restriction; separate steps pass. Do not equate this with the repaired parameter-count issue. |
| Four original Acrylic Letter Clamp draft cases | 0 | 4 | [#101](https://github.com/brainboxemb/lib.py.cad.cbf/issues/101); draft-feature pattern rejected before transmission; separate loft routes pass. |
| Flex Bench Dog Free/Installed configurations | 1 | 1 | [#100](https://github.com/brainboxemb/lib.py.cad.cbf/issues/100); duplicated native parameter in both engines, direct edits pass. |
| **Total** | **14** | **22** | No accepted limitations. |

## Distinguish porting differences from library defects

All twelve Corner Bracket failures are from the sharp and chamfer ports.
Both complete R4 ports match historical STEP exactly. The baseline sharp
port exceeds the original target by 4.068 mm³ in SolidCraft; the chamfer
port by 5.768 mm³. The selective-relief control reduces both discrepancies
to 1.509881 mm³ in both engines. The original CBPF source selects
finishing-generated edges via Edges.from_operation, which CBF does not
expose. Issue #78 now links these measurements. Until a faithful route is
available, the tests retain their original targets, and the discrepancy
remains a porting problem rather than a claimed engine defect.

Measured wrong geometry (#58, #80, #81) stays a raw failure. The register
matches precise build errors, not broad strings such as "wrong geometry";
a changed numerical failure must not be hidden. The new mirror and
single-row face-selection records match the specific observed build
exception, case and backend. Earlier evidence and tests remain available.

## Guide Rail Square follow-up

[Targeted run 52978790703](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52978790703)
adds 14 cases to the baseline: 8 pass and 6 refuse a parameter-driven
rotation on each engine ([#77](https://github.com/brainboxemb/lib.py.cad.cbf/issues/77)). Fixed-dimension full
assemblies and all eight registered STEP comparisons pass. The original
linked-angle tests remain failing; no acceptance decision was made.

## Coverage work

The capability inventory now links the linked-rotation and generated-edge
use cases and the existing native reopen and component-structure tests.
Those links show only the covered scenario, not complete coverage of the
corresponding API. Add the original minimal examples of #90 (pocket floor
hole) and #97 (configuration anchor) plus control models. Both families
use independent closed-form geometry and retain the original behavior.
[Run 52988451631](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52988451631) passed all four new cases in SolidCraft and both controls in MitCAD. The two original MitCAD problems reproduce their upstream issues. The 21-case selected run passed 59 infrastructure tests and generated a report; no full suite was requested for this PR.

Still to investigate: isolate the rounded-slot configuration duplication,
check native CAD behavior separately where upstream attribution is not
established, and extend public API coverage for text, sketch patterns,
hollow combined solids and other uncovered operations. Prioritize a small
reproduction with independent geometry over adding another catalog part.
