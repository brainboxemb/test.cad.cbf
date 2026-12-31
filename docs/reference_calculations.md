# Independent reference calculations

Every model family has its own `verify.py`: it contains the independent
expected volumes, bounds and local material tests. Keep more elaborate
reference calculations, source data, and reproduction instructions in
`cases/<family>/reference/`, next to the models. The reference is not built
by CBF and must not read its generated geometry to establish the target.

| Family | Reference material |
| --- | --- |
| [Corner Bracket](../cases/corner_bracket/reference/README.md) | Historical production STEP with exact provenance and reproduction instructions; analytic seat, inner-corner and edited-state volume formulas in [verify.py](../cases/corner_bracket/verify.py). |
| [Acrylic Letter Clamp](../cases/acrylic_letter/reference/README.md) | All four original independent CadQuery scripts, including the historical transverse design; assembly and insertion calculations. |
| [Flex Bench Dog](../cases/flex_bench_dog/reference/README.md) | Original reference STEP and calculation, new roof construction script and replay of all stored parameter states. |
| [MFT rail parts](../cases/mft_rail/reference/README.md) | Historical insert STEP, original expected YAML, independent insert and bracket scripts and replay of the parameter states. |
| [Bathroom Gap Shelf](../cases/bathroom_shelf/reference/README.md) | Original expected geometry and independent complete printed parts, offset dovetail candidates and placement checks. |
| [HUB75 Panel](../cases/hub75_panel/reference/README.md) | Corrected v2 source JSON, original YAML and independent full panel reconstruction. |
| [SolidCraft upstream regressions](../cases/solidcraft_oracle/reference/README.md) | Pinned upstream recipes and independent analytic equations. |
| [Guide Rail Square](../cases/guide_rail_square/reference/README.md) | Original YAML, independent full printable parts, angled dovetail candidates and measured rail section. |
| Other families | Analytic geometry and probe calculations in each family's `verify.py`. |

## Separate local environment

CadQuery is a development tool for the independent calculations, not a CBF
model or CI dependency. Keep its OpenCascade version separate from the one
used by the regular verification workflow. Tested local tool versions are
listed in [requirements-reference.txt](../requirements-reference.txt).

For example, with Python 3.13 on Linux:

```sh
python3.13 -m venv .venv-reference
source .venv-reference/bin/activate
python -m pip install -r requirements-reference.txt
```

The Acrylic Letter Clamp references additionally use DejaVu Sans Bold at
`/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf`. Install the system
DejaVu font package on Linux. For other platforms, make that font available
or use a disposable Linux environment. Do not copy font files into this
repository. Use the family README for the actual calculation command.

## What to keep

- Executable calculation and diagnostic scripts that determine expected
  geometry or support a finding, not only their final numbers.
- A README with the purpose, inputs, outputs, dependencies, execution
  command, provenance and known limitations.
- Checked-in reference geometry and values where they define the test
  target; for imported source record the immutable source revision and blob.
- Generated measurements and temporary STEP files under `build/reference/`;
  retain links to actual CI runs in the findings. Do not commit repetitive
  temporary outputs or overwrite the original independent reference.

The [source manifest](../cases/reference_sources.json) records the copied
catalog scripts. A unit test checks their exact Git blob identity. Add new
scripts when introducing a calculation; avoid leaving important work only
in a local scratch file or conversation.
