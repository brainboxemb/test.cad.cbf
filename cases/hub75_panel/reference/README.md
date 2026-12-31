# Independent HUB75 reference

The [catalog source](https://github.com/brainboxemb/catalog.cad.cbpf/tree/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/components/hub75_panel/) includes the corrected v2 native JSON. This folder keeps the original JSON, both expected YAML files and the original source provenance, byte for byte. The original SolidCraft container and independent STEP are not retained in the catalog. See sources.json for exact immutable source blobs.

The independent CadQuery reconstruction uses a ruled rectangular loft and ordered cylindrical removals, not the CBF draft or Hole commands. It reconstructs all eight measured bodies. The original nominal values and fixed hardware contract remain unchanged. The earlier independent native source replay is available in the catalog under verify/detailed/; no new run of that historical tool is claimed.

Use the separate reference environment in docs/reference_calculations.md. Run from repository root:

```sh
python -m cases.hub75_panel.reference.replay
```

The report and independent STEP exports go under build/reference/hub75_panel. The script checks volume, exact bounds, validity, all 210 detailed material probes and pairwise interference. It never rewrites the original JSON or expected data.

To compare all actual exported bodies against the independent solid material,
use `--results /path/to/extracted/artifact --cad solidcraft` (or mitcad).
The script matches individual bodies by exact bounds and calculates both
directional material differences; it does not align the geometry or accept
an absent export. The standalone housing routes are also registered in
the normal cross-backend comparison job.

The actual first native run (52968811978) was independently checked with
CadQuery/OCP: 108 individual body comparisons, covering both initial and
reopened STEP states on both backends, all with zero directional material
difference. The six bore walls in every housing-containing export have the
original axial range and area. The new comparison wrapper covers both
files for each scenario. The original SolidCraft Basic native-file parser
failure was a row/column matrix convention error in the test suite, not a
geometry or CAD failure.
