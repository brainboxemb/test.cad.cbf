# Independent Flex Bench Dog reference

The [original catalog](https://github.com/brainboxemb/catalog.cad.cbpf/tree/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/components/flex_bench_dog) is pinned to commit `f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5`. All dimensions are in mm.

| File | Purpose |
| --- | --- |
| [regular-logo-reference.step](regular-logo-reference.step) | Unchanged original nominal Free geometry; Git blob `0b334add2ff25a4fab778487885b8f5c8bbaecf1`. |
| [reference_calculation.py](reference_calculation.py) | Unchanged catalog CadQuery source for the original flat roof, dimensions, logo and Free/Installed geometries. |
| [roof_reference.py](roof_reference.py) | Independent CadQuery construction of the new rounded-cutter and vertical-arch designs. |
| [replay.py](replay.py) | Recalculate all 29 stored targets, compare volume, bounds and material probes, optionally export STEP. |
| [../verify.py](../verify.py) | Checked-in expected numerical values and independent material probes used by the regular CBF tests. |

## Why there are two calculations

The existing production model has a flat slot roof at Z=-4 and four rounded corners in XY. The requested new arc is in a vertical section. The reference construction creates the cutter with either a rounded top perimeter or two semicircular profiles and subtracts it from the independently built head, stem and collar. The cube logo uses a hexagonal ring plus radial bars instead of the CBF sketch islands. Neither reference script imports or runs CBF.

The half-circle has a radius equal to half the slot width and retains the 4 mm minimum solid root. It does not blend the two intersecting central arches. These are geometry checks, not stress or fatigue calculations.

## Reproduce the results

Use the separate [reference environment](../../../docs/reference_calculations.md). From the repository root:

```sh
python -m cases.flex_bench_dog.reference.replay --nominal-only
python -m cases.flex_bench_dog.reference.replay --export-step
python cases/flex_bench_dog/reference/reference_calculation.py --regular-logo
```

The first command checks the four nominal roof targets. The second runs all
stored states, writes measurements and failed probes to
`build/reference/flex_bench_dog/results.json`, and exports independently
constructed STEP files. Pass/fail tolerances are 0.05 mm³ for volume and
0.0001 mm for bounds. The probe classifier uses 1e-7 mm. A mismatch returns
a nonzero exit status; it never replaces the stored expectations or STEP.
The original reference script also supports `--export`; direct it to a new
path under build/ rather than overwriting the retained STEP.

The new replay wrapper is separate from the CAD jobs. It is not evidence that
SolidCraft or MitCAD has passed a model test.
