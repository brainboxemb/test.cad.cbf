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
