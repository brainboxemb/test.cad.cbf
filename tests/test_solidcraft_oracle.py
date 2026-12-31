"""Validate the independent equations and immutable upstream inputs."""
from hashlib import sha1
from json import loads
from math import pi
from pathlib import Path

import pytest

from cases.solidcraft_oracle.verify import coaxial, overlapping, rounded_octagon, lid, disk_union_area

ROOT=Path("cases/solidcraft_oracle/reference")


def test_upstream_source_bytes():
    for row in loads((ROOT/"sources.json").read_text()):
        data=(ROOT/row["file"]).read_bytes()
        assert sha1(f"blob {len(data)}\0".encode()+data).hexdigest()==row["git_blob"]


def test_upstream_analytic_and_freecad_volumes():
    for name,expected in (("38-coincident-cylinders",coaxial),
                          ("42-overlapping-patterns",overlapping),
                          ("34-chamfer-then-fillet",rounded_octagon)):
        data=loads((ROOT/(name+"-expected.json")).read_text())
        assert expected()[0]==pytest.approx(data["volume_mm3"],abs=1e-5,rel=0)


def test_disk_union_and_lid_material():
    assert disk_union_area([(0,0)],5)==pytest.approx(25*pi)
    assert disk_union_area([(0,0),(0,0)],5)==pytest.approx(25*pi)
    assert disk_union_area([(0,0),(20,0)],5)==pytest.approx(50*pi)
    assert lid()[0]==pytest.approx(6703.534401317539+4*88.02)
    assert lid(13)[0]-lid()[0]==pytest.approx(4*1.6*6*(13-11.7))
