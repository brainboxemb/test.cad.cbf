# User manual

Run the Qualification workflow in GitHub Actions. It builds every scenario in
both CAD containers, even if one backend fails. The optional cbf_ref input accepts
a CBF commit, tag or branch; by default the tested commit is in cbf-ref.txt.

For local use, Python 3.12, SolidCraft and MitCAD CLI are required. Install:

```sh
python -m pip install -r requirements-validation.txt
python -m pip install "cbf[solidcraft] @ git+https://github.com/brainboxemb/lib.py.cad.cbf.git@$(cat cbf-ref.txt)"
python -m pytest -q
python -m behave -D cad=solidcraft
python -m behave -D cad=mitcad
python -m qualification.report
```

Open build/output/README.md or index.html. Use a feature path on the Behave
command line to run just that family. Results are written to build/results.
Remove old local results before starting a full qualification; CI starts clean.
If mitcad-cli is not on PATH, set CBF_MITCAD_CLI to its executable.
