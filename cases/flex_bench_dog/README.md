# Flex Bench Dog

Original [CBPF source and independent reference](https://github.com/brainboxemb/catalog.cad.cbpf/tree/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/components/flex_bench_dog). The model retains the 20 mm worktop bore, 0.2 mm diametral interference, 22 mm stop collar, independent 20 mm head and insertion lengths, 1.5 mm cross slot, four R0.5 XY corners, entry/head/collar chamfers and engraved regular cube logo.

The original slot roof is flat at Z=-4. The requested upper slot termination is a separate geometry change, not the existing XY corner radius. This test family keeps the original baseline and tries two routes to a continuous rounded roof (R0.5 before/after the cut) and a full semicircular roof made using two vertical sketches. The latter preserves the original cross below the spring line; the intersection at the center is not a continuous blended surface. It is an experimental control, not an accepted production design. The R0.5 cutter leaves a 0.5 mm flat strip at each arm roof. At R0.75 the independent cutter fillet failed; the direct sketch makes the outer slot mouth a true half-circle, with radius equal to half the width. The highest point stays Z=-4 in both designs. No mechanical stress or fatigue claims follow.

The independent CadQuery reconstruction reproduces the existing flat baseline (11711.406810627539 mm³ versus 11711.40681062187 in the retained reference). The R0.5 roof target is 11715.368438255495 mm³; full semicircular mouth target is 11720.665149080947 mm³. Neither new geometry is approved for the catalog. No catalog changes. Native CBF configuration rows are an alternative to the original checkbox; the latter is not claimed reproduced.

The original source license applies to these model adaptations. Both backends must pass actual builds and independent checks before a result is claimed.

The vertical roof checks now bracket the independently calculated curve by ±0.02 mm at three offsets on each side of all four slot mouths. This distinguishes a true semicircle from a small corner fillet even when the overall volume is close. The logo's three holes use explicit sketch subtraction as required by CBF rather than relying on inferred nesting.

## Reproduce the independent calculations

See [reference/README.md](reference/README.md) for the calculation sources, commands and provenance.

## First complete native run

[Run 52944963154](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52944963154)
passes the original flat, rounded-before-cut, rounded-after-cut and true
semicircular roof models on both SolidCraft and MitCAD, with all specified
native edits and roof-curve probes. The native configuration-table model
fails on both before geometry verification: slot_corner_radius_mm is
added twice. The original configuration case remains unchanged. Two new
controls exercise direct Installed/Free changes on the original flat roof
and the true semicircular mouth, without the configuration table. These
are separate models, not evidence that the configuration error is fixed.
