# Independent MFT rail references

The [catalog source](https://github.com/brainboxemb/catalog.cad.cbpf/tree/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/assemblies/simple_mft_assembly/) is pinned to f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5. The original five expected YAML files and the two independent CadQuery bracket scripts are retained byte for byte. The historical corner insert STEP is retained with its [original provenance](insert-provenance.md); the catalog records a translation of +26.8 mm on Z to the bottom-origin model. The exact source blobs are recorded in sources.json.

Run the original independent bracket scripts with CadQuery 2.8.0 in a separate environment:

```sh
python cases/mft_rail/reference/m8_corner_reference.py
python cases/mft_rail/reference/finished_support_reference.py
```

The nominal bracket volumes are 106440.77072947191 mm³ (corner) and 94152.32520618026 mm³ (seam support). The independent analytical bore and seat edit equations are in ../verify.py. For the insert, that verifier uses the original 6544.030830062914 mm³ and the exact area differences of the two concave root fillets and diagonal notch. A separate sharp control retains all other geometry. No output from CBF defines the target.

The independent insert reconstruction and bracket calculations were checked locally with CadQuery 2.8.0. All nine insert states and twenty bracket states were valid; 753 material classifications matched (including twenty duplicate coordinates subsequently removed from the bracket verifier). The new replay wrapper consolidates these checks using the retained original bracket scripts, including actual reflection of the rear corner:

```sh
python -m cases.mft_rail.reference.replay
```

It writes a JSON report to build/reference/mft_rail/results.json and does not change expectations. The wrapper itself has not yet been run in CI. The original source and reference assets must not be overwritten.

The whole-shape comparison now reads the retained STEP and translates it by
(0, 0, 26.8) mm in memory, as stated in rail_corner_insert.expected.yml.
Both directional material differences are checked against 0.05 mm³. No
automatic alignment or modification of the original STEP is performed.
