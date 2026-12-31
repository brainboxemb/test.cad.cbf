"""Check original guide square checkpoint values and retained source files."""
import hashlib
import json
from pathlib import Path
from cases.guide_rail_square.verify import expected


def test_catalog_sources():
    folder=Path("cases/guide_rail_square/reference")
    for row in json.loads((folder/"sources.json").read_text()):
        data=(folder/row["file"]).read_bytes()
        assert hashlib.sha1(f"blob {len(data)}\0".encode()+data).hexdigest()==row["git_blob"]


def test_original_guide_square_checkpoints():
    assert expected("base","original",0)[0]==152765.84421906146
    assert expected("base","original",3)[0]==174951.1051248873
    assert expected("base","original",6)[0]==174836.57310938014
    assert expected("jaw","original",0)[0]==88063.35294028967
    assert expected("jaw","original",3)[0]==102559.74513215047
