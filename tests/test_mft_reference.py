"""Retain the original catalog source files and independent nominal targets."""
import hashlib
import json
from pathlib import Path

from cases.mft_rail.verify import insert, bracket


def test_retained_mft_reference_files():
    """The source and historical STEP must retain the original Git blob bytes."""
    folder=Path("cases/mft_rail/reference")
    rows=json.loads((folder/"sources.json").read_text())
    for row in rows:
        data=(folder/row["file"]).read_bytes()
        assert hashlib.sha1(f"blob {len(data)}\0".encode()+data).hexdigest()==row["git_blob"]


def test_mft_original_dimensions_and_volumes():
    """Both handed brackets retain the original volume and bounds."""
    assert insert()[0]==6544.030830062914
    for kind,expected in (("corner",106440.77072947191),("support",94152.32520618026)):
        for rear in (False,True):
            assert abs(bracket(kind,rear)[0]-expected)<1e-8
