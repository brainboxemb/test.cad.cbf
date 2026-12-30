# Qualification and findings policy

The suite measures capabilities of CBF and both CAD programs. It does not impose
identical backend support or require workarounds for every limitation.

## Classify before deciding

1. Check the expected geometry and the actual model.
2. Inspect the native commands and errors. When needed, reproduce the operation
   directly in the CAD program without CBF.
3. Record the observed failure, tested revisions, evidence and affected backend.
4. Classify provisionally as CBF core, CBF adapter, CAD bug, CAD limitation,
   CBF design limitation, test defect, infrastructure or unclassified.
5. The repository owner decides whether to accept a limitation, reject it or
   investigate it. A developer's documented design choice is not owner approval.

Use qualification/findings.json for specific reproduced findings. A record is
documented until explicitly accepted; acceptance requires accepted_by and
decision_reference. Do not silently downgrade failures. Match a specific case,
backend, stage, exception and message. A different failure remains unexpected.
A later pass triggers review, not automatic deletion of the finding.

Raw Behave results remain intact. The report adds the classification, so a
documented failure stays visible and fails CI. Even an accepted limitation does
not change the raw Behave exit code in this initial implementation. A separate
qualification gate for accepted limitations can be introduced after approval.

## Capabilities not yet implemented

qualification/capabilities.json is a source-linked inventory, independent of
test results. It distinguishes missing functionality explicitly documented in
the pinned library, documented backend limitations/differences, open upstream
requests whose implementation has not been verified, and untested behavior.
The current inventory was reviewed against CBF cb2b15fa and open issues on
2026-12-30. It is not a complete API audit or automatically refreshed. An open
issue does not prove a feature is missing at every revision.

Record missing functionality even when no executable test can be written yet.
Do not count these items as failed or passed scenarios. When implementing a
test, link the case and record its actual result. A negative test expecting a
clear refusal is different from an unimplemented capability.

## Output

The generated README contains compact totals and links. The failure index
puts unexpected failures and missing results first, then unexpected passes and
documented/accepted limitations. findings.md shows review decisions and
unclassified observations. capabilities.md lists missing features and coverage
gaps by category. The HTML index uses the same result labels and ordering.

The snapshot stores raw and classified counts separately. A capability's linked
case counts show only the explicitly linked external tests, not coverage of every
variant of that capability. The HTML report contains the same ordered categories
and review decisions. The inventory flags a different tested CBF revision for
review rather than presenting historical limitations as verified current facts.

## Native design history and parameter changes

A correct STEP does not prove a correct editable CAD history. The native history
review records the translated commands against proposed choices (#57, #60, #82),
without marking a geometric pass as a failure or accepting a proposal. It is not
a native timeline inspection. Parameter edit scenarios, by contrast, modify the
actual open design and check volume, bounds and local material at each new value,
including a return to the initial value. Wrong geometry remains a raw failure.
The issue reproductions are linked in the capability inventory; do not mark a
reported upstream defect independently reproduced until the run is inspected.

A finding independently verified repaired on a named revision retains its
original signature and evidence, plus the resolving revision and verification
run. It is not a permanent expected failure: its current raw result determines
its classification. A recurrence is a regression. Verified repair is distinct
from accepting an unresolved design or CAD limitation.
