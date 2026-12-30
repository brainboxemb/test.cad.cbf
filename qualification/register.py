"""Read the reviewed findings and capability inventory without changing test evidence."""

import json
from pathlib import Path

ROOT = Path(__file__).parent
CATEGORIES = {
    "cbf_core", "cbf_backend", "cad_bug", "cad_limitation", "design_limitation",
    "test_defect", "not_implemented", "infrastructure", "unclassified",
}
DECISIONS = {"documented", "accepted", "rejected", "unreviewed"}
CAPABILITY_STATES = {
    "not_implemented", "cad_limitation", "documented_limitation",
    "documented_difference", "documented_supported", "documented_refusal",
    "open_request", "not_assessed",
}


def findings():
    """Load findings, which match a case and backend rather than a whole test family."""
    return json.loads((ROOT / "findings.json").read_text(encoding="utf-8"))


def capabilities():
    """Load the source-linked inventory; entries are not executed test results."""
    return json.loads((ROOT / "capabilities.json").read_text(encoding="utf-8"))


def classify(data, finding):
    """Report a known signature separately; raw Behave failures stay unchanged.

    A documented issue is not accepted. A changed failure is unexpected, even
    for an accepted limitation. A passing result requires review of the record.
    """
    raw = data.get("status", "missing")
    if finding is None or raw not in ("passed", "failed", "error"):
        return raw
    # Verified repairs retain their historical record but qualify normally.
    # A recurrence is a new regression, not a previously accepted refusal.
    if finding.get("resolved_revision"):
        return raw
    if raw == "passed":
        return "unexpected_pass"
    match = finding["match"]
    if not (
        data.get("stage") == match["stage"]
        and data.get("exception") == match["exception"]
        and data.get("problem", "").endswith(match["problem"])
    ):
        return raw
    if finding["decision"] == "accepted":
        return "accepted_limitation"
    if finding["decision"] == "rejected":
        return "failed"
    return "documented_failure"
