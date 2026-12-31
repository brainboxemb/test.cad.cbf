"""Select CAD cases before opening a CAD program.

The same immutable plan drives the runner, comparisons, motion checks and
report. Select explicit case IDs or families; never infer a pass from an
old result or from an unselected case.
"""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys

from cases import all_cases

CADS = ("solidcraft", "mitcad")
# A small, real pair of models for changes to scheduling/reporting alone.
SMOKE = ("feature_chains/nested-tooling-row-after",
         "feature_chains/nested-tooling-row-explicit")


def case_locations():
    """Map stable IDs to their Behave example-row file and line."""
    from behave.parser import parse_file

    locations = {}
    for path in sorted(Path("features").glob("*.feature")):
        for outline in parse_file(str(path)).scenarios:
            for examples in outline.examples:
                for row in examples.table.rows:
                    case = row["case"]
                    if case in locations:
                        raise ValueError(f"Duplicate scenario: {case}")
                    locations[case] = (str(path), row.line)
    if set(locations) != {case.id for case in all_cases()}:
        raise ValueError("Scenario and case registrations differ")
    return locations


def explicit_cases(selection, known):
    """Expand comma-separated family names or exact IDs; reject typos."""
    if selection == "all":
        return set(known)
    selected = set()
    for part in selection.split(","):
        token = part.strip()
        matches = {case for case in known if case == token or
                   case.startswith(token + "/")}
        if not matches:
            raise ValueError(f"Unknown test selection: {token!r}")
        selected.update(matches)
    return selected


def comparison_cases(items):
    """Return all case endpoints, excluding retained external STEP files."""
    return {item[side]["case"] for item in items for side in ("left", "right")
            if "case" in item[side]}


def changed_rows(path, base):
    """Identify added or modified JSON entries by ID, including old endpoints."""
    current = json.loads(Path(path).read_text(encoding="utf-8"))
    previous = json.loads(subprocess.check_output(
        ["git", "show", f"{base}:{path}"], text=True))
    old = {row["id"]: row for row in previous}
    new = {row["id"]: row for row in current}
    return [row for key in old.keys() | new.keys() if old.get(key) != new.get(key)
            for row in (old.get(key), new.get(key)) if row is not None]


def affected_cases(paths, known, *, changed_comparisons=(), changed_findings=()):
    """Select changed model cases and families; shared CAD code requires all.

    A change limited to CI/report handling runs a small real comparison pair.
    Documentation and independent unit tests need no CAD by themselves.
    Unknown executable paths use the full suite rather than guessing coverage.
    """
    from verification.equivalence import definitions
    from cases.acrylic_letter.motion import CASES

    known = set(known)
    selected = set()
    smoke = False
    for path in paths:
        parts = path.split("/")
        if path in ("cbf-ref.txt", "requirements-validation.txt",
                    "cases/spec.py", "features/environment.py") or path.startswith("features/steps/"):
            return known, f"Shared CAD execution changed: {path}"
        if path in ("verification/selection.py", "verification/report.py",
                    ".github/workflows/check.yml"):
            smoke = True
        elif path == "verification/comparisons.json":
            selected |= comparison_cases(changed_comparisons)
        elif path == "verification/findings.json":
            selected |= {row["case"] for row in changed_findings}
        elif path == "verification/equivalence.py":
            selected |= comparison_cases(definitions())
        elif path == "verification/motion.py":
            selected |= set(CASES)
        elif path in ("cases/__init__.py", "cases/hierarchy.json", "cases/hierarchy.py",
                      "cases/reference_sources.json", "verification/capabilities.json",
                      "verification/pages.py", "verification/publish.py",
                      "verification/register.py", ".github/workflows/publish.yml",
                      ".github/workflows/native-hole-pattern.yml", "requirements-reference.txt",
                      ".gitignore", "AGENTS.md", "README.md") or path.startswith(
                          ("docs/", "tests/", "probes/")) or path.endswith(".md"):
            continue
        elif len(parts) >= 3 and parts[0] == "cases":
            family = parts[1]
            case = "/".join(parts[1:3])
            if len(parts) >= 4 and case in known:
                selected.add(case)
            else:
                selected |= {id for id in known if id.startswith(family + "/")}
        elif len(parts) == 2 and parts[0] == "features" and path.endswith(".feature"):
            # Feature file names normally match family IDs. Read actual
            # example IDs, rather than assuming a file naming convention.
            selected |= {id for id, location in case_locations().items()
                         if location[0] == path}
        else:
            return known, f"Unmapped executable change: {path}"
    selected &= known
    if smoke:
        selected |= set(SMOKE) & known
    # Include the other endpoint of directly relevant comparisons, so an
    # automatic model change also checks its equivalent construction. One
    # pass avoids unrelated transitive expansion.
    touched = set(selected)
    for pair in definitions():
        endpoints = comparison_cases([pair])
        if endpoints & touched:
            selected |= endpoints & known
    return selected, "Changed cases/families and direct comparison partners" if selected else "No CAD case changes"


def make_plan(selection="all", backend="both", *, event="local", base=""):
    """Build a reproducible manifest for full, targeted or infrastructure-only runs."""
    known = set(case_locations())
    if backend not in ("both", *CADS):
        raise ValueError(f"Unknown backend: {backend}")
    cads = list(CADS) if backend == "both" else [backend]
    if selection == "auto":
        if event != "pull_request" or not base:
            raise ValueError("Automatic selection requires a PR base revision")
        paths = subprocess.check_output(
            ["git", "diff", "--name-only", "--no-renames", base, "HEAD"],
            text=True).splitlines()
        try:
            comparisons = changed_rows("verification/comparisons.json", base) if "verification/comparisons.json" in paths else ()
            findings = changed_rows("verification/findings.json", base) if "verification/findings.json" in paths else ()
        except (OSError, ValueError, subprocess.CalledProcessError):
            selected, reason = known, "Cannot read changed registry: full suite"
        else:
            selected, reason = affected_cases(paths, known,
                changed_comparisons=comparisons, changed_findings=findings)
    else:
        selected = explicit_cases(selection, known)
        reason = "Full suite requested" if selection == "all" else "Explicit selection"
    return {"selection":selection, "reason":reason, "cases":sorted(selected),
            "backends":cads, "full":selected == known and cads == list(CADS),
            "registered_cases":len(known)}


def run(plan, cad, output):
    """Run only selected feature rows and require exactly their fresh results."""
    if cad not in plan["backends"] or not plan["cases"]:
        raise ValueError("No requested cases for this backend")
    locations = case_locations()
    selected = set(plan["cases"])
    paths = {}
    for case in sorted(selected):
        path, line = locations[case]
        paths.setdefault(path, []).append(line)
    target = output / cad
    if target.exists() and any(target.iterdir()):
        raise ValueError(f"Result directory is not empty: {target}; use a fresh output directory")
    # Each Behave location refers to a single Examples row. Use a separate
    # argument for each row; a colon-separated list is not supported.
    # When every row in a feature is selected, load that feature once.
    args = []
    for path, lines in sorted(paths.items()):
        all_lines = {line for source, line in locations.values() if source == path}
        if set(lines) == all_lines:
            args.append(path)
        else:
            args.extend(f"{path}:{line}" for line in sorted(lines))
    command = [sys.executable, "-m", "behave", "-D", f"cad={cad}",
               "--no-capture", "--format", "plain", *args]
    print(f"Selected {len(selected)} cases for {cad}: {', '.join(sorted(selected))}", flush=True)
    code = subprocess.run(command, env={**os.environ,"TEST_OUTPUT":str(output)}).returncode
    actual = {str(path.parent.relative_to(target)) for path in target.glob("*/*/result.json")}
    if actual != selected:
        print(f"Missing selected results: {sorted(selected-actual)}; unexpected results: {sorted(actual-selected)}",
              file=sys.stderr)
        return 1
    return code


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    plan_parser = sub.add_parser("plan")
    plan_parser.add_argument("--selection",required=True)
    plan_parser.add_argument("--backend",default="both",choices=("both",*CADS))
    plan_parser.add_argument("--event",default="local")
    plan_parser.add_argument("--base",default="")
    plan_parser.add_argument("--output",type=Path,default=Path("build/selection.json"))
    run_parser = sub.add_parser("run")
    run_parser.add_argument("--plan",type=Path,default=Path("build/selection.json"))
    run_parser.add_argument("--cad",choices=CADS,required=True)
    run_parser.add_argument("--output",type=Path,default=Path("build/results"))
    args = parser.parse_args()
    if args.action == "run":
        return run(json.loads(args.plan.read_text()),args.cad,args.output)
    plan = make_plan(args.selection,args.backend,event=args.event,base=args.base)
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(plan,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(plan,indent=2))
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"],"a",encoding="utf-8") as file:
            print("plan="+json.dumps(plan,separators=(",",":")),file=file)
            print("has_cases="+str(bool(plan["cases"])).lower(),file=file)
            print("full="+str(plan["full"]).lower(),file=file)
            print("backends="+json.dumps(plan["backends"]),file=file)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"],"a",encoding="utf-8") as file:
            print("## Test selection\n",file=file)
            print(f"{plan['reason']}: {len(plan['cases'])}/{plan['registered_cases']} cases; "
                  f"backends: {', '.join(plan['backends'])}.\n",file=file)
            if not plan["full"]:
                for case in plan["cases"]:
                    print(f"- `{case}`",file=file)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
