# User manual

Run the Test workflow in GitHub Actions. Choose the scope before starting CAD.
Pull requests select changed model cases or families and their direct comparison
partners. Changes to shared CAD execution or the CBF pin require a full run;
documentation-only changes run infrastructure checks without starting CAD.
Main pushes and the nightly run execute the full suite for the public report.

For a manual run, explicitly set `selection` to `all`, a family such as
`bathroom_shelf`, or exact IDs separated by commas, and choose `backend`
(`both`, `solidcraft`, or `mitcad`). The optional `cbf_ref` accepts a
commit, tag or branch; the default is cbf-ref.txt.

From a GitHub CLI terminal in the repository:

```sh
gh workflow run check.yml --ref "$(git branch --show-current)" -f selection=bathroom_shelf/tray-api -f backend=mitcad
gh workflow run check.yml --ref "$(git branch --show-current)" -f selection=bathroom_shelf -f backend=both
```

Manual selection is exact. A comparison requiring a second case or backend is
not run unless both are selected; include both IDs if needed. Partial reports
are Actions artifacts only and never replace the full public report.

For local use, Python 3.12, SolidCraft and MitCAD CLI are required. Install:

```sh
python -m pip install -r requirements-validation.txt
python -m pip install "cbf[solidcraft] @ git+https://github.com/brainboxemb/lib.py.cad.cbf.git@$(cat cbf-ref.txt)"
python -m pytest -q
python -m verification.selection plan --selection bathroom_shelf/tray-api --backend mitcad
python -m verification.selection run --cad mitcad --output build/targeted-results
python -m verification.report --plan build/selection.json --results build/targeted-results --output build/targeted-report
```

Open the chosen report's README.md or index.html. Use a fresh results directory for each run; the selected runner rejects an existing nonempty backend directory. Direct Behave invocation remains available for debugging, but use the selection manifest for consistent reports.
If mitcad-cli is not on PATH, set CBF_MITCAD_CLI to its executable.

## CI status versus CAD test results

A green Test workflow means the requested cases were executed, their
results were recorded and a report was produced. It does not mean all
CAD tests passed. Inspect the report for failed, errored or blocked
tests and comparisons. A red workflow indicates an execution or
infrastructure problem, such as a missing result, a runner crash,
failed framework tests or a report/publication failure.

The selected runner returns success for a complete run with recorded
CAD failures. Direct Behave invocation retains its normal exit code.
Incomplete results do not replace the full public report.

## Results website

The Publish workflow publishes the latest build/main report at
https://brainboxemb.github.io/test.cad.cbf/. It converts the existing Markdown
report to HTML and keeps the model sources, pictures and measurement files.
It does not run either CAD program again. The home page is the compact overview;
all cases, findings and capabilities have separate pages.

Publish writes the rendered website to the gh-pages branch and requests a Pages
build. For initial setup, run Publish to create the branch, then choose Deploy
from a branch in Settings > Pages, select gh-pages and / (root), and save.
Publish also runs when Test completes on main, including when a CAD
test fails. A run that did not publish the current build/main report does not
deploy an older report. No Jekyll processing is required.

Each test family page shows the case purpose, both CAD results and the available
pictures side by side. For failed native parameter edits, the first available
picture of the failing state is shown and labeled with its changed value.
Select the case or image to inspect the full result. Missing pictures are
reported explicitly; the website never substitutes a different model's image.

The report groups cases under basic operations, native CAD behavior and
regressions, and practical parts/assemblies. A design group is not an individual
scenario. Family pages show a representative with both CAD pictures and links
to all non-passing scenarios. Expand the variants to see all other pictures.

The Whole-shape comparisons page links both model states and shows material
present only in each STEP export. A comparison is blocked when one export is
missing and can error if OpenCascade cannot compute a valid difference. Use
these results together with the independent scenario measurements; they are
not included in the CAD scenario totals. The report retains the original
comparison tolerances and shows every equal, different, blocked or errored result.

## Recalculate reference geometry

Use the separate [reference environment and family instructions](reference_calculations.md)
to rerun the independent CadQuery scripts. They are not required to run the
normal CBF tests. New results must be compared with the checked-in targets,
not silently copied over them.
