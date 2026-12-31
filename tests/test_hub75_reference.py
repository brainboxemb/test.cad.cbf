"""Retain the source dimensions, all eight body targets and fixed parameter tables."""
import hashlib
import json
from pathlib import Path

from cases.hub75_panel.verify import PARTS, housing_probes, detail_probes, cases


def test_source_and_original_targets():
    """The corrected v2 JSON and the catalog YAML remain unchanged."""
    folder=Path("cases/hub75_panel/reference")
    for row in json.loads((folder/"sources.json").read_text()):
        data=(folder/row["file"]).read_bytes()
        assert hashlib.sha1(f"blob {len(data)}\0".encode()+data).hexdigest()==row["git_blob"]
    assert len(PARTS)==8
    assert abs(sum(p.volume for p in PARTS)-329208.565465855)<1e-8
    assert len(housing_probes())==191
    assert len(detail_probes())==19
    assert all(not case.edits and not case.native_assembly.parameters for case in cases())
