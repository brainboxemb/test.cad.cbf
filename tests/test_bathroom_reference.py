"""Check the retained original catalog values and source bytes."""
import hashlib
import json
from pathlib import Path

from cases.bathroom_shelf.verify import expected, assembly


def test_catalog_sources():
    folder=Path("cases/bathroom_shelf/reference")
    for row in json.loads((folder/"sources.json").read_text()):
        data=(folder/row["file"]).read_bytes()
        assert hashlib.sha1(f"blob {len(data)}\0".encode()+data).hexdigest()==row["git_blob"]


def test_original_shelf_and_distinct_api_geometry():
    for name,value in (("tray",232926.61021791),("support",104208.89154204),
                       ("housing",56332.33970760),("cover",48255.07645349)):
        assert expected(name,"original")[0]==value
        assert abs(expected(name,"api")[0]-value)>0.1
    for mode in ("original","api"):
        for travel in (0,20,40):
            assert len(assembly(mode,travel)[-1])==7


def test_full_assembly_matches_catalog_hardware():
    """Original guide envelope dimensions and all 31 nominal placements."""
    from cases.bathroom_shelf.verify import hardware,full_assembly
    from math import isclose

    for kind,volume in (("bolt",574.27543994),("sleeve",235.90690475),
                        ("washer",98.57532349),("nut",139.56616372)):
        assert isclose(hardware(kind)[0],volume,rel_tol=0,abs_tol=1e-8)
    for mode in ("original","api"):
        for travel in (0,20,40):
            parts=full_assembly(mode,travel)[-1]
            assert len(parts)==31
            assert len({p.name for p in parts})==31
