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

## Results website

The Results pages workflow publishes the latest build/main report at
https://brainboxemb.github.io/test.cad.cbf/. It converts the existing Markdown
report to HTML and keeps the model sources, pictures and measurement files.
It does not run either CAD program again. The home page is the compact overview;
all cases, findings and capabilities have separate pages.

For initial setup, enable GitHub Pages in repository Settings > Pages, choose
GitHub Actions as the source, then run Results pages manually. It also runs when
Qualification completes on main, including when a CAD test fails. A run that did
not publish the current build/main report does not deploy an older report.
