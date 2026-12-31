"""Test scope selection, actual Behave row filtering and partial reports."""
import json
from pathlib import Path
import subprocess
import sys

import pytest

from cases import all_cases
from verification.selection import affected_cases, case_locations, explicit_cases, make_plan
from verification.equivalence import evaluate
from verification.motion import evaluate_motion
from verification.report import generate


def test_explicit_scope():
    known = set(case_locations())
    case = "bathroom_shelf/tray-api"
    assert explicit_cases(case, known) == {case}
    family = explicit_cases("bathroom_shelf", known)
    assert case in family and all(id.startswith("bathroom_shelf/") for id in family)
    assert explicit_cases("bathroom_shelf, "+case, known) == family
    with pytest.raises(ValueError):
        explicit_cases("bathroom_shelf/unknown", known)
    with pytest.raises(ValueError):
        explicit_cases("", known)
    assert make_plan(case,"mitcad")["backends"] == ["mitcad"]
    assert not make_plan(case)["full"]
    assert make_plan()["full"]


def test_automatic_scope():
    known = set(case_locations())
    selected,_ = affected_cases(["cases/bathroom_shelf/tray-api/model.py"],known)
    assert selected == {"bathroom_shelf/tray-api"}
    selected,_ = affected_cases(["cases/bathroom_shelf/verify.py",
                                "features/bathroom_shelf.feature","cases/hierarchy.json"],known)
    assert selected == {id for id in known if id.startswith("bathroom_shelf/")}
    assert affected_cases(["docs/design.md","tests/test_cases.py"],known)[0] == set()
    assert affected_cases(["cbf-ref.txt"],known)[0] == known
    assert affected_cases(["verification/geometry.py"],known)[0] == known
    selected,_ = affected_cases(["verification/selection.py",".github/workflows/check.yml"],known)
    assert 0 < len(selected) < len(known)


def test_behave_selects_only_requested_example_rows(tmp_path):
    """Verify the installed Behave's actual line selector, without starting CAD."""
    feature = tmp_path / "example.feature"
    feature.write_text(
        "Feature: selection\n"
        "  Scenario Outline: case <case>\n"
        "    Given test case \"<case>\"\n"
        "    Examples:\n"
        "      | case |\n"
        "      | first |\n"
        "      | second |\n"
        "      | third |\n",encoding="utf-8")
    steps = tmp_path / "steps"
    steps.mkdir()
    (steps/"steps.py").write_text(
        "from behave import given\n"
        "@given('test case \"{case}\"')\n"
        "def step(context,case):\n"
        "    with open('seen.txt','a') as f: f.write(case+'\\n')\n",
        encoding="utf-8")
    result = subprocess.run([sys.executable,"-m","behave","--format","plain",
                             str(feature)+":6",str(feature)+":8"],cwd=tmp_path,capture_output=True,text=True)
    assert result.returncode == 0,result.stdout+result.stderr
    assert (tmp_path/"seen.txt").read_text().splitlines() == ["first","third"]


def test_partial_report_does_not_count_unselected_as_failed(tmp_path):
    case = "bathroom_shelf/tray-api"
    plan = make_plan(case,"mitcad")
    results = tmp_path/"results"
    folder = results/"mitcad"/case
    folder.mkdir(parents=True)
    (folder/"result.json").write_text(json.dumps({"status":"passed","points":[]}))
    # An unselected backend result must not be used, even if a stale file exists.
    stale = results/"solidcraft"/case
    stale.mkdir(parents=True)
    (stale/"result.json").write_text(json.dumps({"status":"failed","points":[]}))
    output = tmp_path/"report"
    generate(results,output,"test","",plan=plan)
    snapshot = json.loads((output/"snapshot.json").read_text())
    assert snapshot["selection"]["cases"] == [case]
    assert snapshot["raw_status"]["mitcad"] == {"passed":1}
    assert snapshot["raw_status"]["solidcraft"] == {"not_selected":1}
    assert not snapshot["observations"]
    assert not (output/"mft_rail").exists()
    assert "Every selected case passed" in (output/"failures.md").read_text()
    assert not any(row["left"]["backend"]=="solidcraft" for row in snapshot["equivalence"])
    assert snapshot["motion"] == []
    # Missing selected exports remain blocked, even in a targeted run.
    assert evaluate(tmp_path,{case},("mitcad",))[0]["status"] == "blocked"
    assert evaluate_motion(tmp_path,[c for c in all_cases() if c.id==case],("mitcad",)) == []


def test_scope_diff_with_shallow_checkout(tmp_path):
    """Two depth-one commits suffice to compare trees, without their history."""
    origin = tmp_path / "origin"
    origin.mkdir()
    def git(directory, *args):
        return subprocess.check_output(["git", "-C", str(directory), *args], text=True).strip()
    git(origin, "init", "-q")
    git(origin, "config", "user.name", "Test")
    git(origin, "config", "user.email", "test@example.invalid")
    model = origin / "model.py"
    model.write_text("model = 1\n")
    git(origin, "add", ".")
    git(origin, "commit", "-qm", "base")
    base = git(origin, "rev-parse", "HEAD")
    model.write_text("model = 2\n")
    git(origin, "commit", "-qam", "head")
    work = tmp_path / "checkout"
    subprocess.run(["git", "clone", "-q", "--depth=1", "--no-tags",
                    origin.as_uri(), str(work)], check=True)
    assert git(work, "rev-parse", "--is-shallow-repository") == "true"
    git(work, "fetch", "--depth=1", "--no-tags", "--no-recurse-submodules", "origin", base)
    assert git(work, "diff", "--name-only", "--no-renames", base, "HEAD") == "model.py"
    assert git(work, "rev-list", "--count", "HEAD") == "1"
