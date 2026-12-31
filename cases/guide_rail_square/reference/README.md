# Independent guide square calculations

Original catalog YAML files are retained unchanged, with source blobs in sources.json. The reference construction uses CadQuery 2.8.0, independent rounded profiles, prism cuts for every recess, explicit diagonal ribs, a locator loft and measured key chamfers. The offset API geometry is an independent candidate, not an expectation that it matches the original.

```sh
python -m cases.guide_rail_square.reference.replay
```

Run in the separate environment from docs/reference_calculations.md. The replay compares all stored individual edit states and the three printed assembly positions, reporting errors without updating expectations. The independent historical Festool section is retained as historical_festool.py. The replay now builds the original 300 mm rail and checks its section, volume, bounds and interference with both printable parts at all three travel positions. Physical fit and continuous motion remain outside this stage.
