"""Known limitations must never hide an unrelated failure or imply acceptance."""

from cases import all_cases
from qualification.register import (
    CAPABILITY_STATES, CATEGORIES, DECISIONS, capabilities, classify, findings,
)


def test_register_references_real_cases():
    ids = {case.id for case in all_cases()}
    records = findings()
    assert len({r["id"] for r in records}) == len(records)
    assert len({(r["case"],r["backend"]) for r in records}) == len(records)
    for record in records:
        assert record["case"] in ids
        assert record["backend"] in {"solidcraft","mitcad"}
        assert record["category"] in CATEGORIES
        assert record["decision"] in DECISIONS
        if record["decision"] == "accepted":
            assert record.get("accepted_by") and record.get("decision_reference")
    inventory = capabilities()
    assert len({r["id"] for r in inventory}) == len(inventory)
    for row in inventory:
        assert row["solidcraft"] in CAPABILITY_STATES
        assert row["mitcad"] in CAPABILITY_STATES
        assert row["source"].startswith("https://")
        coverage = row["coverage"]
        if coverage.endswith("/"):
            assert any(case.startswith(coverage) for case in ids)
        elif coverage != "not_tested":
            assert coverage in ids


def test_documented_is_not_accepted():
    record = findings()[0]
    failure = {**record["match"], "status": "failed"}
    assert classify(failure, record) == "documented_failure"
    assert classify(failure, {**record,"decision":"accepted"}) == "accepted_limitation"
    assert classify(failure, {**record,"decision":"rejected"}) == "failed"
    assert classify({**failure,"problem":"wrong geometry"}, record) == "failed"
    assert classify({**failure,"stage":"export"}, record) == "failed"
    assert classify({"status":"passed"}, record) == "unexpected_pass"
    assert classify({"status":"missing"}, record) == "missing"
    assert classify(failure, None) == "failed"


def test_report_preserves_raw_failures_and_separates_inventory(tmp_path):
    import json
    from qualification.report import generate

    finding = findings()[0]
    folder = tmp_path / "results" / finding["backend"] / finding["case"]
    folder.mkdir(parents=True)
    (folder / "result.json").write_text(json.dumps({**finding["match"], "status": "failed"}))
    output = tmp_path / "output"
    generate(tmp_path / "results", output, "other-revision", "")
    report = json.loads((output / "snapshot.json").read_text())
    assert report["status"]["solidcraft"]["documented_failure"] == 1
    assert report["raw_status"]["solidcraft"]["failed"] == 1
    assert report["status"]["solidcraft"].get("accepted_limitation",0) == 0
    assert len(report["capabilities"]) == len(capabilities())
    assert "Review required" in (output / "capabilities.md").read_text()
    assert "DOCUMENTED / OPEN" in (output / "index.html").read_text()
    assert "Not implemented according to the pinned documentation" in (output / "index.html").read_text()


def test_verified_repair_does_not_hide_a_recurrence():
    """A fixed finding remains a regression test rather than a permanent exception."""
    record = next(item for item in findings() if item.get("resolved_revision"))
    assert record["resolution_evidence"].startswith("https://")
    assert classify({"status":"passed"},record) == "passed"
    assert classify({**record["match"],"status":"failed"},record) == "failed"
