# Design

The library is the software under test, not the source of expected geometry.
The same Behave scenarios run in SolidCraft and MitCAD with the same model
source and independent expectations. Each case has a checked-in model.py; the family verify.py calculates independent expectations and requires no CBF import.

Each scenario builds a new design with the public Forge API, measures it, exports
STEP and checks the exported solids with OpenCascade (OCP). The validator checks
validity, volume and local material at specified coordinates. Native volume and
bounds are also checked. Native solid count is specified only where both programs
promise the same grouping. A wrong equal-volume edge selection must fail local probes.

A case has a stable ID and a written intent, a separate model file, expected volume, bounds, material
probes and a provenance reference. Negative tests require a CBF error during build
with the specified reason; an export or validator crash is not a valid refusal.

## Output

Main contains hand-written sources only. Actions retain native logs, STEP, pictures
and JSON results. The output artifact contains a compact README, one README per family,
a case page, and a simple HTML index. The latest main run replaces build/main without
history; PR reports remain artifacts. Missing results are never marked passed.
The workflow resolves CBF once, pins the resulting SHA for both jobs and records it
in the report. CAD container version v0.3.20 matches the current library workflow.

## Limits

Local point checks are not a proof of complete geometric equivalence. The first
suite covers axis-aligned booleans, selected rims, merged faces, mirrored patterns
and several earlier regressions. Independent STEP checks do not yet test native
history editability or every possible topology. Extend with named sketch faces,
lofts, shells, splits, parameter edits and three-dimensional boolean layouts.

## First verification review

Run 52783832692 (CBF cb2b15fa) built 178 SolidCraft cases: 170 passed,
8 failed. Review of the eight showed two invalid expectations for a subsequent
operation with an empty operand and six incorrect rotation expectations in the
suite. CBF rotates around the first operand's origin, (-20, 0, 0) in these cases,
not the world origin. The test expectations have been corrected to the documented
contract, retaining all cases and local checks. MitCAD did not start because its
container has no git executable; the workflow now checks out the pinned CBF
source separately. No CBF bug is claimed from those eight failures.

## Three-dimensional boolean and split coverage

The new combining_3d family partitions space at every input box boundary. Its
oracle uses set operations on rectangular cells, exact cell volumes and outer
bounds. The center of every cell is tested in the exported STEP. This catches
local differences even when volume and bounds match. Empty intermediate operands
are excluded from the positive cases; dedicated negative cases remain in combining.
The split family verifies two disconnected legs, cut order, both split directions,
three offsets and selected chamfers.

## Named sketch faces, shell and worktop

The sketch_faces family adds a hole and a raised post to an extruded rectangle,
then selects a single corner through its two named outline segments. All other
corners must stay sharp. The shell family combines three coplanar faces, shells
through each of the three references and cuts two or three floor holes. The
worktop family ports the geometric intent of an earlier CBPF consumer regression,
with independent formulas for the circular and stadium-shaped chamfers.

## Clipped-face stress cases

The second pocket extends beyond the stock and overlaps the first. Its bottom
face remains partially present and merges into the first pocket floor. For x > 30
its center is outside the stock, targeting the limitation documented in CBF's
SolidCraft merged-face tracker. Either source floor must identify the same concave
edge. Test both operand orders; the native face name must not affect the result.
This is a candidate verification requirement, not an assertion that the current
CBF implementation already supports it.

## Verification infrastructure checks

The check job tests the report and scenario registration before starting both
CAD jobs. The independent validator itself is tested using two STEP models made
directly with OpenCascade: equal volume but a pocket at the wrong location.
A point on the boundary must not be accepted as material. The output includes a
separate failure index and a machine-readable snapshot containing the exact CBF
revision, suite revision and CAD image tag.

## Model files and session lifetime

Each family contains a README, one independent verify.py and ordinary model.py
files in its case folders. Behave refers to stable case IDs. The runner loads
those files directly and copies them unchanged to the result artifact. The
verifier contains only expectations, not CBF code or model-source templates.

Each backend job starts one Forge session before all scenarios. Forge.build
clears the design before sending a new model. A failed operation is recorded;
only a failed design reset permits reopening the CAD session. The report records
session starts, recovery attempts and elapsed time. The structure tests check
that every model has a scenario and that verification is independent.

## Live edits and native command plan

The parameter_edits family keeps the same model open while changing its native
parameters or configurations. Every state is measured and exported separately.
A baseline STEP mismatch is reported but does not suppress later edits. The
common measurement helper checks native volume, STEP volume, bounds, solid count
and local material without deriving any expected values from CBF.

The native_history family additionally records the translated commands against
upstream proposals. A geometry pass remains a geometry pass; the proposed native
history is a separate review observation. No program is restarted for an edit.

The STEP volume check uses adaptive OpenCascade integration at 1e-10 and retains
the fixed-order volume in result.json for diagnosis. A synthetic NURBS ellipse
STEP regression tests the validator independently. Geometric acceptance
tolerances are unchanged; the integration method is not selected based on the
expected volume or CAD backend.

## Parameter operation coverage

The parameter_primitives family follows issue #83 with separate model files
for cones, spheres, tori, tapered boxes, extrusions, holes, fillets, chamfers,
draft, sketch placement, mirror planes and circular solid patterns. The verifier
calculates the expected cross sections and placements without using CBF.
This is not a full mutation test of every native command.

## Verification hierarchy

The design index in cases/hierarchy.json groups stable case IDs by purpose,
family and test-design concept. The runner is unchanged; every scenario still
runs. The report counts design groups and individual scenarios separately.
Pages displays one representative per design and expandable variant details,
with all non-passing variants linked outside the collapsed section. The index
is included in snapshot.json so a Publish-only run uses the matching revision.
The practical parts and assemblies category is the focus for new complex
models; repeated elementary variants remain useful regressions.

The mirrored through-cut controls retain the original expectation and record
actual native command arguments and refusal details. A diagnostic control is
a variant within the existing design group. Session counters are held in a
mutable mapping at the run level so recovery increments survive Behave's
scenario context cleanup. No additional engine starts are needed.

## Native feature-step verification (CBF cf8a06c2)

The feature_chains family checks explicit feature patterns using actual
transmitted native commands and independent geometry. The expected feature
reference counts are case metadata, not generated model code. Parameter
changes use the existing CAD session and measure every state. The nested
pattern check requires native feature targets without prescribing an exact
internal decomposition for its second pattern. The compound-tool comparison
keeps the documented MitCAD limitation visible rather than expecting a refusal
as a successful geometry result.

## Whole-shape comparison

verification/comparisons.json lists selected equivalent construction routes,
including a native parameter edit versus a fresh model made using separate
cuts or joins. The report job uses existing STEP files from the two CAD jobs.
It does not start either CAD program. OpenCascade cuts each exported solid
with the other and integrates the remaining volumes adaptively. The sum of
both differences must be at most 0.02 mm³. The independent analytic and local
checks still apply, since equivalent models can be equally wrong.

Only single solids are compared here. Missing exports are blocked; invalid
solids or boolean failures are comparison errors, not attributed CBF defects.
Comparison outcomes are recorded in the report, including differences, errors
and blocked exports. They do not determine the CI execution status or count
as CAD scenario outcomes.

## Original catalog reference geometry

The Corner Bracket family uses an immutable historical production STEP copied
from the CBPF catalog. Its original Git blob is checked by a test. Reference
comparisons retain the original catalog's 0.05 mm³ total difference tolerance;
ordinary equivalent-construction comparisons still use 0.02 mm³. Reference
and variant volume expectations are independent of the CBF-generated result.
The report exposes blocked or different results without adjusting the target.

## Individual assembly geometry

Cases with a nonempty parts tuple require each expected solid placement to
match one measured solid by volume and world bounds in both the native engine
and exported STEP. The STEP checker calculates exact bounds and adaptive
volumes for each solid, then measures each pair's positive-volume intersection.
Touching faces are permitted; unintended overlap above 1e-7 mm³ fails.
This check is independent of export order and supplements global measurements.
It does not establish linked native definitions or continuous insertion clearance.

## Native assembly structure

The native file test reads the saved SolidCraft document.json or MitCAD v2
JSON, in addition to measuring its exported geometry. It checks the original
component names, one shared definition for each pair of rails or jaws, their
parent and actual affine placements, and the saved user parameter table.
Every leaf definition must own native features. Component, occurrence and
feature IDs and ownership must survive the first original parameter edit.
A changed native file format or unknown schema is a visible test failure,
not an excuse to fall back to geometry alone.

## Independent assembly motion

The report job checks the nominal exported STEP of all three original clamp
assemblies and the editable top-loft alternative. No CAD process is started.
The family specifies actual moving and fixed parts, original sample positions
and positive retention stops. For the longitudinal side jaw and vertical
bridge, an interior STEP cross-section is extended along the insertion axis.
The original solid must fit in the initial prism. Material outside it plus
the intersection of the extended prism and fixed part must stay below the
original clearance limit. Rectangular envelopes bound the wood and acrylic
translation in the vertical design. The inward jaw and top jaw checks remain
sampled, not continuous proofs. These results have a separate report;
a blocked original route remains blocked, even if another route passes.

## Test execution scope

The selection manifest lists exact case IDs, CAD backends and the reason for
the run. It is generated before either CAD container starts and is shared
by both backend jobs and the report. PRs select changed models/families and
direct comparison partners; shared geometry/runner changes and pin changes
require the full suite. Scheduling/report changes alone use a small real
comparison pair. Unknown executable changes use the full suite, not a guess.
Manual runs select an exact family or case list and may use a single backend.
Structure tests always run.

Behave receives Examples-row locations, so unselected models are not built.
The runner rejects stale output and checks that every requested case has a
fresh result, with no extras. Whole-shape and motion checks run only for
requested cases and backends; selected missing exports remain blocked.
Partial reports contain only the selected case pages and mark an unselected
backend explicitly. Missing selected results are an execution failure.
Only full, complete runs on main may publish the main report. Main merges and scheduled runs preserve full regression
coverage, rather than running it for every model edit.

## CI execution status and test outcomes

This is a verification suite, not a release gate for the CBF library.
A green Test workflow means that its infrastructure checks passed, the
selected CAD scenarios ran to completion, and the report was generated
and uploaded. It does not mean all CAD behavior is correct.

The selected runner requires exactly one fresh terminal result per case
and backend, valid case/backend identities, a clean CAD session shutdown,
and a normal Behave exit consistent with the results. A recorded failed
or errored case is an outcome, not an infrastructure failure. Missing,
skipped, malformed or unexpected results, a runner crash or an unclosed
session make the execution fail. The report job checks the downloaded
results again before publication. Incomplete runs do not overwrite the
public report.

Scenario failures, geometry mismatches, blocked or different STEP
comparisons and assembly motion failures remain visible in the report
with their original expectations. They do not make a completed workflow
red. Direct Behave invocation still returns its normal test exit code.
A failure in the test framework itself, dependency installation, report
generation or publication remains a CI failure.

### Checkout depth

Each job checks out one commit without tags. Only the PR scope-selection job
needs another revision: it fetches the exact PR base SHA at depth one, if it
is not already present. The comparison uses the two trees directly, so no
merge-base search or full commit history is needed. The CBF checkout uses
the resolved immutable SHA at depth one as well. This avoids downloading
historical source and model revisions for an individual test run.
