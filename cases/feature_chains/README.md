# Native feature chains in practical parts

These models exercise CBF's new feature-step pattern API from [PR #61](https://github.com/brainboxemb/lib.py.cad.cbf/pull/61). They need CBF cf8a06c2 or later; earlier versions do not support this syntax.

The counterbored flange, pin-fin heatsink and nested tooling plate check multi-step patterns and local geometry. The three mounting-post cases compare an explicitly repeated compound tool, its shorthand fallback and a chain of separate join/cut operations. The rounded-rim model checks the new rounded rectangle implementation with a downstream edge selection and live radius edits.

Actual native pattern targets are recorded independently from the geometric checks. For an explicit feature chain, the expected number of native feature references must match. A nested pattern must target features, but its exact internal decomposition is not prescribed. A documented unsupported tool is a finding, not a passing geometric scenario.

[Behave specification](../../features/feature_chains.feature) · [Verification](verify.py)

## Equivalent construction and failure isolation

The tooling plate reproduces QF-005. A single row before/after finishing, a nested
pattern before final finishing, and independently placed cuts isolate the first
operation that fails. The reference models for the flange and heatsink build
separate cuts/joins without patterns. The post-build comparison measures material
present in only one of the exported STEP files, in addition to the existing
independent volume, bounds and local-material checks. These are variants of the
existing designs, not additional independent engineering parts.
