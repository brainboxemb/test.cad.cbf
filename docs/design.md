# Design

The library is the software under test, not the source of expected geometry.
The same Behave scenarios run in SolidCraft and MitCAD with the same model
source and independent expectations. The Python case definitions require no CBF import.

Each scenario builds a new design with the public Forge API, measures it, exports
STEP and checks the exported solids with OpenCascade (OCP). The validator checks
validity, volume and local material at specified coordinates. Native volume and
bounds are also checked. Native solid count is specified only where both programs
promise the same grouping. A wrong equal-volume edge selection must fail local probes.

A case has a stable ID and a written intent, source, expected volume, bounds, material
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
