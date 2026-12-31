# Bathroom Gap Shelf

The [original catalog](https://github.com/brainboxemb/catalog.cad.cbpf/tree/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/subassemblies/bathroom_gap_shelf/) is a 220 mm shelf for a 140 mm gap, with two adjustable supports, each consisting of A, B1 and B2. These cases retain the complete four printable parts and their seven-part assembly. The seven-body cases are retained as separate diagnostics. Additional cases include the original guide bolts, sleeves, washers and nuts, giving the complete 31-body assembly. The original 0, 20 and 40 mm travel states of the printed parts are retained.

The CBF revision is advanced to 912e4666 for Dovetail and Compensation. This requires a full regression run of the existing suite; the new pin is not yet a tested replacement.

## Is Dovetail a drop-in replacement?

No. The original tray joint has a 7 mm root, 12 mm tip, 3.1 mm height, 0.6 mm tip land and only R0.2 tip corners. Its groove uses a horizontal 0.3 mm allowance and a 0.3 mm roof allowance. CBF uses clearance normal to the flank and rounds all section corners. The original 7.6 mm mouth becomes about 7.849 mm before root rounding; the 45 degree flank shoulder moves from 2.5 to 2.376 mm. The three vertical housing keys have only R0.35 tip corners; the original cover groove uses R0.25 tip corners. A CBF Dovetail uses R0.35 at the foot and R0.65 at the expanded tip of the groove. The API designs are therefore separate candidates, not claimed equivalent to the original.

| Printed part | Original volume (mm³) | API candidate (mm³) |
| --- | ---: | ---: |
| Tray | 232926.610 | 232775.826 |
| Support A | 104208.892 | 104220.746 |
| Housing B1 | 56332.340 | 56339.016 |
| Cover B2 | 48255.076 | 48237.975 |

Independent CadQuery reconstruction reproduces the four original catalog nominal volumes and predicts the changed API volumes. The initial independent reconstruction was checked at 24 part states. The final reference trims its temporary foot-round construction below the interface, which corrects the candidate housing volume. A cover probe was moved out of the groove. The replay script checks the final reference and all six printed assembly states; its complete rerun is still pending. These are geometric checks, not physical fit or load tests. The ten printed-part and printed-assembly scenarios have now passed on both native CAD engines.

See [reference/README.md](reference/README.md) for reproduction and original expectations. Catalog source and CBF implementation are unchanged.

## First native results

[Run 52960952270](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52960952270): Both SolidCraft and MitCAD pass all ten printed-part and printed-assembly scenarios, including 38 native parameter edits per engine. Independent full-material comparisons of all 16 nominal single-part STEP exports against their corresponding CadQuery reconstructions give zero difference in both directions. The original and API variants are checked against their own independent targets, not against one another.

The four separate hardware references have been reconstructed locally and agree with the original catalog volumes. The independent complete 31-solid assemblies are valid and show zero positive-volume interference at 0, 20 and 40 mm travel for both designs. Total material volumes are 656050.4498648 mm³ (original) and 655902.5252534 mm³ (API). Both complete assembly cases now pass on both native CAD programs. They preserve all guide stack placements and check pairwise overlap, not just outer bounds.

## Completed full native runs

[Run 52964393739](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52964393739), CBF 912e4666:

- All 16 shelf scenarios pass on each backend: four original and four API printed parts, four guide hardware parts, two seven-solid assemblies and two 31-solid assemblies.
- 46 native parameter changes per backend, including both complete assemblies at 0, 40 and restored 20 mm. Every placed part matches the independent volume and bounds; all 465 solid pairs in each complete assembly state are checked for interference.
- The previous 450 scenarios retain exactly the same failing case IDs on each engine after advancing the CBF pin: 452/466 SolidCraft and 444/466 MitCAD.
- The actual downloaded STEP files show zero material difference in all twelve single-part cross-backend comparisons and eighteen return-to-start comparisons. The thirty comparisons are registered in the normal report.
- All four complete nominal assemblies were compared body by body with independent CadQuery solids at their measured world positions: 124 matched solids, zero directional material differences and no unmatched solids.

These results establish complete nominal geometry and sampled native travel. They do not establish continuous motion or physical fit, or native component ownership after reopening. The two dovetail designs remain separate and the original catalog is unchanged.
