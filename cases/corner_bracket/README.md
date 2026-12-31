# Catalog Corner Bracket

This is the actual [CBPF Corner Bracket](https://github.com/brainboxemb/catalog.cad.cbpf/blob/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/components/corner_bracket/cbpf/corner_bracket.py), not the simpler MFT bracket. All three original design variants retain the 60 × 60 mm arms, 24 mm width, 12 mm wall, R4/4 mm/ sharp inner corner, outer 6 mm bevel, 3 mm arm-end bevels, 2 mm broad-face bevels, 0.6 mm print relief and four stepped M5 seats.

CBF does not expose a direct equivalent to CBPF's `Edges.from_operation(...)` (see [#78](https://github.com/brainboxemb/lib.py.cad.cbf/issues/78)). The complete ports therefore place the three outer/arm-end bevel faces in the named outline. One R4 route retains the native inner fillet; the alternative uses an explicitly named arc. The inner chamfer variant names its bevel in the outline. The side bevel and print-relief operations remain native and selective. The first attempt is an unverified port, not a claim that the resulting tip junctions are identical.

Both revolved seats retain the full stepped axial section, using local revolve axes and transformed placements, followed by two native feature patterns. The original source uses arbitrary AxisLine origins; CBF uses sketch-local axes.

The original independent volumes and dimensions are unchanged (0.01 mm³ and 0.0001 mm). The fillet port also follows nine cumulative native parameter changes using the original catalog volume-delta formula. Both R4 candidates are compared against the immutable historical production STEP with the catalog's 0.05 mm³ reference tolerance. Reference STEP origin and license are recorded in reference/README.md. The stage controls isolate the original native corner machining and the screw seats without broad-face finishing; they are not substitutes for the full model.

[Behave specification](../../features/corner_bracket.feature) · [Verification](verify.py)

## First independent verification

[Run 52838336808](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52838336808)
built both complete R4 routes on both CAD engines, passed their geometry
checks, and measured zero material difference in both directions against the
unchanged production STEP. The native R4 route also passed nine cumulative
edits on both backends. Both feature-pattern commands target the actual revolved
cut features. The two diagnostic stages pass both engines.

The sharp and chamfer alternatives build but exceed the original volume
by 4.068/4.608 mm³ (sharp, SC/MC) and 5.768/6.253 mm³ (chamfer).
The first sharp SC difference is 4.068 to three decimals. The print-relief
selection uses the whole mounting-face perimeter and may include unwanted
inner junctions. This is a port-selection hypothesis, not a confirmed engine
defect. Explicit-face-pair diagnostic variants retain the exact volume target;
they may omit the junctions against the generated structural bevels, which
CBF currently cannot select individually (#78).

The original 41 parameter edits are now specified across the three product
variants, plus twelve for the alternate R4 route. The three direct-diameter
scenarios share the original checked-in model files and start fresh. The
native save/reopen adapter uses the existing process and the engine workspace,
because Forge exposes save but not reopen. Native persistence, parameter table
identity and the expanded edits must not be claimed verified before evidence;
this implementation checks geometry and editability, not the exact parameter
table or a further change after the final reopened state.

## Expanded test results

[Run 52843651597](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52843651597)
confirms both R4 constructions and all twelve cumulative edits in both
programs. MitCAD also saves and reopens the R4 diameter test successfully,
including the two native edits between reopens. SolidCraft rejected the test
adapter's file.open command; use doc.open instead and rerun. Do not edit an
empty document if reopening fails.

The explicit face-pair variants reduce the remaining excess to 1.509881 mm³
for both variants on both engines. This points to a shared selection or
construction gap rather than a difference between the CAD programs. The
original 0.01 mm³ tolerance remains unchanged. The additional generated-face
selection required by the original CBPF relief is not exposed by CBF #78.

## Reproduce the independent calculations

See [reference/README.md](reference/README.md) for the calculation sources, commands and provenance.
