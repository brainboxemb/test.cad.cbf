"""Write a compact README, one family page, case details and a simple HTML index."""

import argparse
import html
import json
import shutil
from collections import Counter
from pathlib import Path

from cases import all_cases
from cases.hierarchy import hierarchy
from verification.register import capabilities, classify, findings
from verification.equivalence import evaluate
from verification.motion import evaluate_motion

CADS = ("solidcraft", "mitcad")
INVENTORY_REVISION = "cb2b15fa9f773b11454d6a43e35eeae9f8c9cacc"


def write(path, content):
    """Create parent directories and write a UTF-8 report."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def cell(status):
    """Keep absent runs distinct from failures and passes."""
    return {
        "passed": "PASS",
        "not_selected": "NOT SELECTED", "failed": "FAIL", "error": "ERROR", "missing": "NOT RUN",
        "documented_failure": "DOCUMENTED / OPEN",
        "accepted_limitation": "ACCEPTED LIMITATION",
        "unexpected_pass": "UNEXPECTED PASS",
    }.get(status, status.upper())


def generate(results, output, revision, run, suite_revision='', image_version='', plan=None):
    """Join results by case ID, keeping missing backend results visible."""
    output.mkdir(parents=True, exist_ok=True)
    cases = all_cases()
    design_index = hierarchy(cases)
    all_ids = {case.id for case in cases}
    selected = all_ids if plan is None else set(plan["cases"])
    cads = CADS if plan is None else tuple(plan["backends"])
    if not selected or not selected <= all_ids or not cads or not set(cads) <= set(CADS):
        raise ValueError("Invalid or empty report selection")
    full = selected == all_ids and set(cads) == set(CADS)
    if plan is not None and plan["full"] != full:
        raise ValueError("Incorrect full-suite flag")
    cases = [case for case in cases if case.id in selected]
    # The complete hierarchy is checked first, then projected onto this run.
    for category in design_index:
        for family in category["families"]:
            for model in family["models"]:
                model["cases"] = [name for name in model["cases"]
                                  if family["id"]+"/"+name in selected]
                if model["cases"] and model["representative"] not in model["cases"]:
                    model["representative"] = model["cases"][0]
            family["models"] = [model for model in family["models"] if model["cases"]]
        category["families"] = [family for family in category["families"] if family["models"]]
    design_index = [category for category in design_index if category["families"]]
    registered = [item for item in findings() if item["case"] in selected and item["backend"] in cads]
    known = {(item['case'], item['backend']): item for item in registered}
    inventory = capabilities()
    observations = []
    histories = []
    sessions = {}
    for cad in cads:
        path = results / cad / 'session.json'
        if path.is_file():
            sessions[cad] = json.loads(path.read_text(encoding='utf-8'))
    equivalent = evaluate(results, selected, cads)
    write_equivalence(output, equivalent)
    motion = evaluate_motion(results, cases, cads)
    write_motion(output, motion)
    groups = {}
    totals = {cad: Counter() for cad in CADS}
    raw_totals = {cad: Counter() for cad in CADS}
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
            finding = known.get((case.id, cad))
            raw = "missing"
            if cad not in cads:
                status = raw = "not_selected"
                details += [f"## {cad}: NOT SELECTED", ""]
            elif (source / "result.json").is_file():
                data = json.loads((source / "result.json").read_text())
                raw = data["status"]
                status = classify(data, finding)
                # Keep small diagnostics on the output branch. STEP files remain
                # in Actions artifacts, so the branch stays small.
                dest.mkdir(parents=True, exist_ok=True)
                for file in ("result.json", "model.py", "commands.txt", "picture.png", *[p.name for p in source.glob("edit-*.png")]):
                    if (source / file).is_file():
                        shutil.copyfile(source / file, dest / file)
                details += [f"## {cad}: {cell(status)}", "",
                            f"[Measurements and probes]({cad}/result.json) · [Commands]({cad}/commands.txt)", ""]
                if finding:
                    details += [f"Finding: [{finding['id']}](../../findings.md) · {finding['decision']} · raw result: {raw}", ""]
                    if finding.get("resolved_revision"):
                        details += [f"Previously verified repaired at {finding['resolved_revision']}; current result is checked normally.", ""]
                if (dest / "picture.png").exists():
                    details += [f"![{cad}]({cad}/picture.png)", ""]
                details += ["```json", json.dumps({
                    key: data.get(key) for key in ("expected","measured","step_volume","step_fixed_volume","step_integration_error","problem","assertions")
                }, indent=2), "```", ""]
                if data.get("traceback"):
                    details += ["Python exception traceback:", "```text", data["traceback"], "```", ""]
                    print(f"{cad} {case.id}: {data['traceback']}")
                if "native_commands" in data:
                    commands = data["native_commands"]
                    bad_commands = [cmd for cmd in commands if cmd["error"]
                                    or cmd["response"].get("failed_features")
                                    or cmd["response"].get("applied") is False]
                    details += ["### Actual native command evidence", "",
                                "The full sequence is in result.json. Engine refusals:", "",
                                "```json", json.dumps(bad_commands, indent=2), "```", ""]
                    print(f"{cad} {case.id}: {raw}")
                    for command in bad_commands:
                        print(json.dumps(command, default=str)[:8000])
                if "feature_plan" in data:
                    details += ["### Actual native feature pattern targets", "",
                                "```json", json.dumps(data["feature_plan"], indent=2), "```", ""]
                    print(f"{cad} {case.id} feature plan: {json.dumps(data['feature_plan'])}")
                if "history" in data:
                    history = data["history"]
                    histories.append({"case": case.id, "backend": cad, **history})
                    details += ["Native command plan (proposal, not accepted):", "```json", json.dumps(history, indent=2), "```", ""]
                if "step_parts" in data:
                    details += ["### Individual assembly solids and interference", "",
                                "```json", json.dumps({
                                    "expected": data.get("expected", {}).get("parts", []),
                                    "native": data["measured"]["parts"],
                                    "step": data["step_parts"],
                                    "overlaps": data["overlaps"],
                                }, indent=2), "```", ""]
                if "edits" in data:
                    details += ["### Native parameter changes", "", "| Change | Native / expected volume (mm³) | Result |", "| --- | ---: | --- |"]
                    initial = "; ".join(data.get("initial_errors", [])).replace("|", "/") or "PASS"
                    details.append(f"| As built | {data.get('measured', {}).get('volume', '-')} / {case.volume:.3f} | {initial} |")
                    for number, edit in enumerate(data["edits"], 1):
                        expected = edit["expected"]
                        actual = edit.get("measured", {}).get("volume")
                        errors = "; ".join(edit["errors"]).replace("|", "/") or "PASS"
                        image = f" · [picture]({cad}/edit-{number:02}.png)" if (dest / f"edit-{number:02}.png").exists() else ""
                        details.append(f"| {expected['name']} = {expected['value']}{image} | {actual if actual is not None else '-'} / {expected['volume']:.3f} | {errors} |")
                    details += ["", "All local probe coordinates and expected values are in result.json.", ""]
                if "persistence" in data:
                    details += ["### Native save and reopen", "",
                                "```json", json.dumps(data["persistence"], indent=2), "```", ""]
                    for state in data["persistence"]:
                        print(f"{cad} {case.id} {state['state']}: {state['errors'] or 'PASS'}")
                wrong = [p for p in data.get("points", []) if p["actual"] != p["expected"]]
                if wrong:
                    details += ["Wrong material probes:", "```json", json.dumps(wrong, indent=2), "```", ""]
            else:
                details += [f"## {cad}: MISSING", ""]
            if cad in cads and (status != "passed" or finding):
                observations.append({"case": case.id, "backend": cad, "status": status,
                                     "raw": raw, "finding": finding["id"] if finding else None})
            statuses[cad] = status
            totals[cad][status] += 1
            raw_totals[cad][raw] += 1
        write(output / case.id / "README.md", "\n".join(details))
        groups.setdefault(family, []).append((name, statuses))
        rows.append((case.id, statuses))
    header = ["# CBF test results", "", f"CBF revision: `{revision}`",
              f"Suite revision: `{suite_revision or 'local'}`",
              f"CAD container tag: `{image_version or 'local'}`", "",
              f"**Scope: {'full' if full else 'targeted'} — {len(cases)}/{len(all_ids)} registered cases; {', '.join(cads)}.**",
              (plan["reason"] if plan else "All registered cases requested."),
              "Only comparisons with all required cases and backends in scope are evaluated.", "",
              "CI success indicates a complete execution and report, not that all CAD tests passed. The results below retain individual failures.", "",
              f"[Actions run and STEP files]({run})" if run else "Local run.", "",
              "[HTML results](index.html) · [Failed and missing cases](failures.md) · [Findings and decisions](findings.md) · [Capability inventory](capabilities.md) · [Native history review](native_history_review.md) · [Whole-shape comparisons](equivalence.md) · [Assembly motion](motion.md)", "",
              "| Backend | Pass | Unexpected fail/error | Documented open | Accepted limitation | Unexpected pass | Not run/other |",
              "| --- | ---: | ---: | ---: | ---: | ---: | ---: |"]
    for cad, count in totals.items():
        bad = count["failed"] + count["error"]
        documented = count["documented_failure"]
        accepted = count["accepted_limitation"]
        changed = count["unexpected_pass"]
        remaining = len(cases)-count["passed"]-bad-documented-accepted-changed
        header.append(f"| {cad} | {count['passed']} | {bad} | {documented} | {accepted} | {changed} | {remaining} |")
    motion_counts = Counter(row["status"] for row in motion)
    header += ["", "Nominal assembly motion (separate from scenario counts): "
               + ", ".join(f"{count} {status}" for status,count in sorted(motion_counts.items()))+"."]
    comparison_counts = Counter(row["status"] for row in equivalent)
    header += ["", "Whole-shape comparisons (separate from scenario counts): "
               + ", ".join(f"{count} {status}" for status, count in sorted(comparison_counts.items())) + ".",
               "", "CAD sessions (one per backend unless recovery is needed):", ""]
    for cad, session in sessions.items():
        header.append(f"- {cad}: {session['session_starts']} starts, {session['recovery_attempts']} recovery attempts, {session['seconds']} s.")
    design_count = sum(len(f["models"]) for category in design_index for f in category["families"])
    header += ["", "Documented/open and accepted limitations are not counted as passes. Raw Behave failures remain failures.",
               "", f"**{design_count} design groups · {len(cases)} scenarios per backend.**",
               "A design group is a shared test concept; the scenario count includes its variants.", ""]
    for category in design_index:
        header += [f"## {category['title']}", "",
                   "| Family | Design groups | Scenarios | SolidCraft pass | MitCAD pass |",
                   "| --- | ---: | ---: | ---: | ---: |"]
        for family in category["families"]:
            key = family["id"]
            members = groups[key]
            counts = [sum(s[cad] == "passed" for _,s in members) for cad in CADS]
            header.append(f"| [{family['title']}]({key}/README.md) | {len(family['models'])} | {len(members)} | {counts[0]} | {counts[1]} |")
            page = [f"# {family['title']}", "", family["summary"], "",
                    "| Case | SolidCraft | MitCAD |", "| --- | --- | --- |"]
            for name, status in members:
                page.append(f"| [{name}]({name}/README.md) | {cell(status['solidcraft'])} | {cell(status['mitcad'])} |")
            write(output / key / "README.md", "\n".join(page)+"\n")
        header.append("")
    write(output / "README.md", "\n".join(header)+"\n")
    failures = ["# Failed and missing cases", "",
                "| Case | SolidCraft | MitCAD |", "| --- | --- | --- |"]
    for case_id, status in sorted(rows, key=lambda row: (min(priority(row[1][cad]) for cad in CADS), row[0])):
        if any(status[cad] != "passed" for cad in cads):
            failures.append(f"| [{case_id}]({case_id}/README.md) | {cell(status['solidcraft'])} | {cell(status['mitcad'])} |")
    if len(failures) == 4:
        failures = ["# Failed and missing cases", "", "Every selected case passed on the requested backend(s)."]
    write(output / "failures.md", "\n".join(failures)+"\n")
    inventory = attach_coverage(inventory, rows)
    write_register_pages(output, registered, inventory, observations, revision)
    history_page = ["# Native CAD command history review", "", "Proposed native operation choices, separate from geometry and acceptance decisions.", "", "| Case | Backend | Target | Observation |", "| --- | --- | --- | --- |"]
    for item in histories:
        history_page.append(f"| [{item['case']}]({item['case']}/README.md) | {item['backend']} | {item['target']} | {item['status']} |")
    write(output / "native_history_review.md", "\n".join(history_page)+"\n")
    if histories:
        print("\n".join(history_page))
    write(output / "snapshot.json", json.dumps({
        "cbf_revision": revision,
        "suite_revision": suite_revision,
        "cad_image_version": image_version,
        "run": run,
        "cases_per_backend": len(cases),
        "selection": {"cases":sorted(selected),"backends":list(cads),"full":full,
                      "registered_cases":len(all_ids),"reason":plan["reason"] if plan else "Full suite"},
        "design_groups": design_count,
        "design_index": design_index,
        "status": {cad: dict(totals[cad]) for cad in CADS},
        "raw_status": {cad: dict(raw_totals[cad]) for cad in CADS},
        "observations": observations,
        "native_history": histories,
        "equivalence": equivalent,
        "motion": motion,
        "sessions": sessions,
        "capabilities": inventory,
    }, indent=2)+"\n")
    document = [
        '<!doctype html><html lang="en"><meta charset="utf-8"><title>CBF results</title>',
        '<style>body{font:16px system-ui;max-width:1000px;margin:2rem auto;padding:0 1rem}table{border-collapse:collapse;width:100%}td,th{padding:.35rem;border-bottom:1px solid #ccc;text-align:left}.passed{color:#176b36}.failed,.error,.missing{color:#b00020}.documented_failure,.accepted_limitation,.unexpected_pass{color:#9a5500}</style>',
        '<h1>CBF verification results</h1>',
        '<p>CI success indicates a complete execution and report, not that all CAD tests passed. The results below retain individual failures.</p>',
        f'<p>CBF revision: {html.escape(revision)}</p>',
        f'<p>Scope: {"full" if full else "targeted"} — {len(cases)}/{len(all_ids)} cases; {", ".join(cads)}.</p>',
        f'<p>Suite revision: {html.escape(suite_revision or "local")} · CAD image: {html.escape(image_version or "local")}</p>',
        '<p><a href="failures.md">Failed and missing cases</a> · <a href="findings.md">Findings and decisions</a> · <a href="capabilities.md">Capability inventory</a></p>',
        '<table><thead><tr><th>Backend</th><th>Passed</th><th>Unexpected failure</th><th>Documented open</th><th>Accepted limitation</th><th>Unexpected pass</th><th>Not run / other</th></tr></thead><tbody>',
    ]
    for cad in CADS:
        count = totals[cad]
        values = [count["passed"], count["failed"]+count["error"], count["documented_failure"],
                  count["accepted_limitation"], count["unexpected_pass"]]
        values.append(len(cases)-sum(values))
        document.append(f"<tr><td>{cad}</td>"+"".join(f"<td>{value}</td>" for value in values)+"</tr>")
    document += ['</tbody></table><p>Documented does not mean accepted. These labels preserve raw Behave failures.</p>',
                 '<h2>Findings and decisions</h2><table><thead><tr><th>Finding</th><th>Classification</th><th>Decision</th><th>Observation</th></tr></thead><tbody>']
    for finding in registered:
        obs = next((o for o in observations if o["finding"] == finding["id"]), {})
        document.append("<tr><td>"+html.escape(finding["id"]+" — "+finding["title"])+"</td>"
                        + "".join(f"<td>{html.escape(value)}</td>" for value in (
                            finding["category"],finding["decision"],cell(obs.get("status","missing"))))
                        + "</tr>")
    document += ['</tbody></table><h2>Capabilities</h2>',
                 '<p>Documented inventory, not additional test passes or failures. Open requests are not verified missing features.</p>']
    if revision != INVENTORY_REVISION:
        document.append("<p>Inventory source revision differs from this build; review it before drawing conclusions.</p>")
    for title, select in capability_groups():
        document.append(f"<h3>{html.escape(title)}</h3><table><thead><tr><th>Capability</th><th>SolidCraft</th><th>MitCAD</th><th>External coverage</th></tr></thead><tbody>")
        for item in inventory:
            if select(item):
                values = (item["title"],item["solidcraft"],item["mitcad"],item["coverage"])
                document.append("<tr>"+"".join(f"<td>{html.escape(v)}</td>" for v in values)+"</tr>")
        document.append("</tbody></table>")
    document += ['<h2>Cases</h2><table><thead><tr><th>Case</th><th>SolidCraft</th><th>MitCAD</th></tr></thead><tbody>']
    for case_id, status in sorted(rows, key=lambda row: (min(priority(row[1][cad]) for cad in CADS), row[0])):
        document.append(f'<tr><td><a href="{html.escape(case_id)}/README.md">{html.escape(case_id)}</a></td>'
                        + ''.join(f'<td class="{html.escape(status[cad])}">{cell(status[cad])}</td>' for cad in CADS) + '</tr>')
    document.append('</tbody></table></html>')
    write(output / "index.html", "\n".join(document))


def write_equivalence(output, rows):
    """Link both exported states, and distinguish wrong geometry from blocked checks."""
    page = ["# Whole-shape comparisons", "",
            "Independent OpenCascade boolean differences in both directions. Equal means "
            "the sum of material present in only one export is within its stated tolerance. "
            "This does not replace the analytic expectations or prove identical CAD history.", "",
            "Blocked means a STEP export is missing; error means the independent comparison failed. "
            "Neither counts as a pass. Raw CAD scenario results are unchanged.", "",
            "| Comparison | Left | Right | Result | Left only (mm³) | Right only (mm³) | Tolerance (mm³) |",
            "| --- | --- | --- | --- | ---: | ---: | ---: |"]
    for row in rows:
        def link(info):
            if "reference" in info:
                return f"[Retained production STEP]({info['source']})"
            return f"[{info['backend']}: {info['file']}]({info['case']}/README.md)"
        values = [f"{row[key]:.6g}" if key in row else "-" for key in ("left_only_mm3", "right_only_mm3")]
        page.append(f"| {row['id']} | {link(row['left'])} | {link(row['right'])} | {row['status']} | {' | '.join(values)} | {row['tolerance_mm3']} |")
        print(f"Comparison {row['id']} {row['left']['backend']}: {row['status']}; "
              f"left only {values[0]}, right only {values[1]}; {row.get('problem', '')}")
    write(output / "equivalence.md", "\n".join(page)+"\n")
    write(output / "equivalence.json", json.dumps(rows, indent=2)+"\n")


def write_motion(output, rows):
    """Report nominal sampled paths, conservative envelopes and retention stops."""
    page = ["# Assembly motion", "",
            "Independent checks on the exported nominal assembly. A sampled path "
            "is not a continuous clearance proof. Continuous checks use a verified "
            "containing section prism or rectangular envelope. The bound includes "
            "any material outside the initial envelope. Original clearance limit "
            "1e-7 mm³; positive stop must exceed 0.01 mm³.", "",
            "Wood and acrylic are absent from insertion steps where the original "
            "assembly procedure installs them afterwards. Parameter edits and "
            "static interference remain in the CAD scenario reports.", "",
            "| Case | Backend | Result | Checks passed |",
            "| --- | --- | --- | ---: |"]
    for row in rows:
        checks = row.get("checks",[])
        page.append(f"| [{row['case']}]({row['case']}/README.md) | {row['backend']} | "
                    f"{row['status']} | {sum(c['passed'] for c in checks)}/{len(checks)} |")
        print(f"Motion {row['case']} {row['backend']}: {row['status']}; "
              f"{sum(c['passed'] for c in checks)}/{len(checks)} checks")
    for row in rows:
        page += ["",f"## {row['case']} — {row['backend']}", ""]
        if row.get("problem"):
            page += [row["problem"], ""]
        page += ["| Check | Volume (mm³) | Required | Result |",
                 "| --- | ---: | --- | --- |"]
        for check in row.get("checks",[]):
            page.append(f"| {check['check']} | {check['volume_mm3']:.9g} | "
                        f"{check['relation']} {check['limit_mm3']} | "
                        f"{'PASS' if check['passed'] else 'FAIL'} |")
    write(output / "motion.md","\n".join(page)+"\n")
    write(output / "motion.json",json.dumps(rows,indent=2)+"\n")


def priority(status):
    """Put unexpected problems first, then open decisions, then passing results."""
    order = {"failed": 0, "error": 0, "missing": 1, "unexpected_pass": 2,
             "documented_failure": 3, "accepted_limitation": 4, "passed": 6}
    return order.get(status, 1)


def attach_coverage(inventory, rows):
    """Report execution counts for linked cases without claiming complete feature coverage."""
    result = []
    for item in inventory:
        key = item["coverage"]
        matched = [status for case, status in rows if case == key or
                   (key.endswith("/") and case.startswith(key))]
        counts = {cad: dict(Counter(status[cad] for status in matched)) for cad in CADS}
        result.append({**item, "linked_results": counts, "linked_cases": len(matched)})
    return result


def capability_groups():
    """Order explicit missing features, known differences, requests and coverage gaps."""
    return (
        ("Not implemented according to the pinned documentation", lambda i: "not_implemented" in (i["solidcraft"],i["mitcad"])),
        ("Documented backend differences, refusals and limitations", lambda i: i["solidcraft"].startswith("documented_") or i["mitcad"].startswith("documented_") or "cad_limitation" in (i["solidcraft"],i["mitcad"])),
        ("Open upstream requests (implementation not independently established)", lambda i: "open_request" in (i["solidcraft"],i["mitcad"])),
        ("External test coverage gaps (not a missing-feature claim)", lambda i: i["solidcraft"] == i["mitcad"] == "not_assessed"),
    )


def write_register_pages(output, registered, inventory, observations, revision):
    """Separate measured findings, documented capabilities and test coverage gaps."""
    page = ["# Findings and decisions", "",
            "Documented does not mean accepted. These labels do not change the raw CAD test result.", "",
            "| ID | Finding | Classification | Decision | Current observation |",
            "| --- | --- | --- | --- | --- |"]
    for item in sorted(registered, key=lambda row: (row["decision"] == "accepted", row["id"])):
        observation = next((o for o in observations if o["finding"] == item["id"]), {})
        page.append(f"| {item['id']} | [{item['title']}]({item['case']}/README.md) | {item['category']} | {item['decision']} | {cell(observation.get('status', 'missing'))} |")
    for item in registered:
        page += ["", f"## {item['id']}", "", item["decision_note"], "",
                 f"Attribution: {item['owner']}.", "",
                 f"[Architecture source]({item['source']}) · [Reproduction run]({item['evidence']})"]
        if item.get("resolved_revision"):
            page += ["", f"Verified repaired at `{item['resolved_revision']}` · [Verification run]({item['resolution_evidence']}). Any recurrence remains a failure."]
    page += ["", "## Unclassified observations", "",
             "| Case | Backend | Result | Source |", "| --- | --- | --- | --- |"]
    origins = {case.id: case.origin for case in all_cases()}
    for obs in sorted(observations, key=lambda o: (priority(o["status"]), o["case"], o["backend"])):
        if obs["status"] in ("failed", "error", "missing", "skipped"):
            origin = origins[obs["case"]]
            source = f"[Upstream]({origin})" if origin.startswith("https://") else origin
            page.append(f"| [{obs['case']}]({obs['case']}/README.md) | {obs['backend']} | {cell(obs['status'])} | {source} |")
    write(output / "findings.md", "\n".join(page)+"\n")
    page = ["# Capability inventory", "",
            "Source-linked snapshot, not an execution result or an acceptance decision. "
            "Open requests may already be implemented in later revisions. Not assessed means unknown, not unsupported.", ""]
    page += [f"Inventory source revision: `{INVENTORY_REVISION}`.", ""]
    if revision != INVENTORY_REVISION:
        page += ["**Review required:** inventory source revision differs from this build.", ""]
    for title, select in capability_groups():
        page += [f"## {title}", "", "| ID | Capability | SolidCraft | MitCAD | External coverage | Source / note |", "| --- | --- | --- | --- | --- | --- |"]
        for item in inventory:
            if select(item):
                coverage = item["coverage"]
                if coverage != "not_tested":
                    coverage = f"[{coverage}]({coverage.rstrip('/')}/README.md)"
                    counts = item["linked_results"]
                    coverage += f" — linked passes SC {counts['solidcraft'].get('passed', 0)}/{item['linked_cases']}, MC {counts['mitcad'].get('passed', 0)}/{item['linked_cases']}"
                page.append(f"| {item['id']} | {item['title']} | {item['solidcraft']} | {item['mitcad']} | {coverage} | [Source]({item['source']}) — {item['note']} |")
        page.append("")
    write(output / "capabilities.md", "\n".join(page))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results", type=Path, default=Path("build/results"))
    parser.add_argument("--output", type=Path, default=Path("build/output"))
    parser.add_argument("--revision", default=Path("cbf-ref.txt").read_text().strip())
    parser.add_argument("--run", default="")
    parser.add_argument("--suite-revision", default="")
    parser.add_argument("--image-version", default="")
    parser.add_argument("--plan", type=Path, help="Selection manifest from the CAD runner")
    args = parser.parse_args()
    plan = json.loads(args.plan.read_text()) if args.plan else None
    generate(args.results, args.output, args.revision, args.run, args.suite_revision, args.image_version, plan)
