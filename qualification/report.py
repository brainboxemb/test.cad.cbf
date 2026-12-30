"""Write a compact README, one family page, case details and a simple HTML index."""

import argparse
import html
import json
import shutil
from collections import Counter
from pathlib import Path

from cases import all_cases

CADS = ("solidcraft", "mitcad")


def write(path, content):
    """Create parent directories and write a UTF-8 report."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def cell(status):
    """Keep absent runs distinct from failures and passes."""
    return {"passed": "PASS", "failed": "FAIL", "error": "ERROR"}.get(status, status.upper())


def generate(results, output, revision, run, suite_revision='', image_version=''):
    """Join results by case ID, keeping missing backend results visible."""
    output.mkdir(parents=True, exist_ok=True)
    cases = all_cases()
    groups = {}
    totals = {cad: Counter() for cad in CADS}
    rows = []
    for case in cases:
        family, name = case.id.split("/")
        statuses = {}
        details = [f"# {name}", "", case.description, "", f"Source: {case.origin}", "",
                   "```python", case.source.rstrip(), "```", ""]
        for cad in CADS:
            source = results / cad / case.id
            dest = output / case.id / cad
            status = "missing"
            if (source / "result.json").is_file():
                data = json.loads((source / "result.json").read_text())
                status = data["status"]
                # Keep small diagnostics on the output branch. STEP files remain
                # in Actions artifacts, so the branch stays small.
                dest.mkdir(parents=True, exist_ok=True)
                for file in ("result.json", "model.py", "commands.txt", "picture.png"):
                    if (source / file).is_file():
                        shutil.copyfile(source / file, dest / file)
                details += [f"## {cad}: {cell(status)}", "",
                            f"[Measurements and probes]({cad}/result.json) · [Commands]({cad}/commands.txt)", ""]
                if (dest / "picture.png").exists():
                    details += [f"![{cad}]({cad}/picture.png)", ""]
                details += ["```json", json.dumps({
                    key: data.get(key) for key in ("expected","measured","step_volume","problem","assertions")
                }, indent=2), "```", ""]
                wrong = [p for p in data.get("points", []) if p["actual"] != p["expected"]]
                if wrong:
                    details += ["Wrong material probes:", "```json", json.dumps(wrong, indent=2), "```", ""]
            else:
                details += [f"## {cad}: MISSING", ""]
            statuses[cad] = status
            totals[cad][status] += 1
        write(output / case.id / "README.md", "\n".join(details))
        groups.setdefault(family, []).append((name, statuses))
        rows.append((case.id, statuses))
    header = ["# CBF qualification results", "", f"CBF revision: `{revision}`",
              f"Suite revision: `{suite_revision or 'local'}`",
              f"CAD container tag: `{image_version or 'local'}`", "",
              f"[Actions run and STEP files]({run})" if run else "Local run.", "",
              "[HTML results](index.html) · [Failed and missing cases](failures.md)", "", "| Backend | Pass | Fail/error | Missing/other |",
              "| --- | ---: | ---: | ---: |"]
    for cad, count in totals.items():
        bad = count["failed"] + count["error"]
        header.append(f"| {cad} | {count['passed']} | {bad} | {len(cases)-count['passed']-bad} |")
    header += ["", "| Family | Cases | SolidCraft pass | MitCAD pass |", "| --- | ---: | ---: | ---: |"]
    for family, members in groups.items():
        counts = [sum(s[cad] == "passed" for _,s in members) for cad in CADS]
        header.append(f"| [{family}]({family}/README.md) | {len(members)} | {counts[0]} | {counts[1]} |")
        page = [f"# {family}", "", "| Case | SolidCraft | MitCAD |", "| --- | --- | --- |"]
        for name, status in members:
            page.append(f"| [{name}]({name}/README.md) | {cell(status['solidcraft'])} | {cell(status['mitcad'])} |")
        write(output / family / "README.md", "\n".join(page)+"\n")
    write(output / "README.md", "\n".join(header)+"\n")
    failures = ["# Failed and missing cases", "",
                "| Case | SolidCraft | MitCAD |", "| --- | --- | --- |"]
    for case_id, status in rows:
        if any(status[cad] != "passed" for cad in CADS):
            failures.append(f"| [{case_id}]({case_id}/README.md) | {cell(status['solidcraft'])} | {cell(status['mitcad'])} |")
    if len(failures) == 4:
        failures = ["# Failed and missing cases", "", "Every case passed on both backends."]
    write(output / "failures.md", "\n".join(failures)+"\n")
    write(output / "snapshot.json", json.dumps({
        "cbf_revision": revision,
        "suite_revision": suite_revision,
        "cad_image_version": image_version,
        "run": run,
        "cases_per_backend": len(cases),
        "status": {cad: dict(totals[cad]) for cad in CADS},
    }, indent=2)+"\n")
    document = [
        '<!doctype html><html lang="en"><meta charset="utf-8"><title>CBF results</title>',
        '<style>body{font:16px system-ui;max-width:1000px;margin:2rem auto;padding:0 1rem}table{border-collapse:collapse;width:100%}td,th{padding:.35rem;border-bottom:1px solid #ccc;text-align:left}.passed{color:#176b36}.failed,.error,.missing{color:#b00020}</style>',
        '<h1>CBF qualification results</h1>',
        f'<p>CBF revision: {html.escape(revision)}</p>',
        f'<p>Suite revision: {html.escape(suite_revision or "local")} · CAD image: {html.escape(image_version or "local")}</p>',
        '<p><a href="failures.md">Failed and missing cases</a></p>',
        '<table><thead><tr><th>Backend</th><th>Passed</th><th>Total</th></tr></thead><tbody>',
    ]
    for cad in CADS:
        document.append(f'<tr><td>{cad}</td><td>{totals[cad]["passed"]}</td><td>{len(cases)}</td></tr>')
    document += ['</tbody></table><h2>Cases</h2><table><thead><tr><th>Case</th><th>SolidCraft</th><th>MitCAD</th></tr></thead><tbody>']
    for case_id, status in rows:
        document.append(f'<tr><td><a href="{html.escape(case_id)}/README.md">{html.escape(case_id)}</a></td>'
                        + ''.join(f'<td class="{html.escape(status[cad])}">{cell(status[cad])}</td>' for cad in CADS) + '</tr>')
    document.append('</tbody></table></html>')
    write(output / "index.html", "\n".join(document))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results", type=Path, default=Path("build/results"))
    parser.add_argument("--output", type=Path, default=Path("build/output"))
    parser.add_argument("--revision", default=Path("cbf-ref.txt").read_text().strip())
    parser.add_argument("--run", default="")
    parser.add_argument("--suite-revision", default="")
    parser.add_argument("--image-version", default="")
    args = parser.parse_args()
    generate(args.results, args.output, args.revision, args.run, args.suite_revision, args.image_version)
