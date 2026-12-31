# Independent bathroom shelf references

The original expected YAML is retained at catalog commit f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5; see sources.json for exact source blobs. The reference construction and replay compare complete solids, not just simplified test coupons. The candidate section uses geometric offset equations and independent planar wire rounding; the original profiles retain their original selective radii. CadQuery is a separate development dependency (requirements-reference.txt).

Run from the repository root:

```sh
python -m cases.bathroom_shelf.reference.replay
```

The report is written under build/reference/bathroom_shelf. The calculation does not call CBF or rewrite expected values. The hardware placements in assembly.expected.yml are retained for the complete 31-solid tests.

Use `--include-hardware` to also build the original fastener envelopes and all 31 placements at each of the three positions. The bolt, sleeve, washer and nut are checked against independent analytic volumes, not candidate measurements. Metal threads are intentionally not modeled, as in the catalog.

To compare the actual CAD STEP files with independent material:

```sh
python -m cases.bathroom_shelf.reference.compare_exports --results /path/to/extracted/artifact --cad mitcad
```

Add `--include-hardware` for the four standalone guide parts. The command measures the two directional differences and fails if an export is missing, invalid or differs by more than 0.1 mm³. It does not align or change the CAD geometry.

## Observed results

[Run 52960952270](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52960952270): all 16 available nominal part exports (eight models on each backend) have zero material difference from the independent solids in both directions. The original and candidate shapes are not compared as if identical. Independent construction of all 31 solids at the six mode/travel combinations gives valid parts and no positive-volume overlap. The subsequent [full native run](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52964393739) passes all 16 cases per engine, including both complete 31-solid assemblies. The full nominal STEP comparison matches all 124 individual solids to the independent reference, with zero directional material difference. The reference environment is separate from the CBF builds.

Use `--include-assemblies` with compare_exports to check all 31 placed solids of each complete nominal assembly as well as the standalone parts. The match uses their world bounds and does not change or align the CAD export.
