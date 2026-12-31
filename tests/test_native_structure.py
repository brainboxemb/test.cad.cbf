"""Check native-document structure without starting either CAD application."""

import json
from copy import deepcopy
from types import SimpleNamespace
from zipfile import ZipFile

import pytest

from cases.spec import NativeAssembly
from verification.native_structure import (
    IDENTITY, ROTATED, matrix, read_native, structure_errors, identity_errors,
)


@pytest.mark.parametrize("cad",["solidcraft","mitcad"])
def test_shared_component_file_identity(tmp_path,cad):
    """Two jaws must reference one native definition and retain its feature IDs."""
    expected = NativeAssembly("Clamp",(("Jaw",2),),(("width",5,"mm"),))
    if cad == "solidcraft":
        path = tmp_path / "model.sc"
        def row_matrix(transform):
            return tuple(zip(*(*transform,(0,0,0,1)),strict=True))
        doc = {"format":"solidcraft/107",
               "components":[{"id":1,"name":"Clamp"},{"id":3,"name":"Jaw"}],
               "occurrences":[{"id":2,"component":1,"parent":0,"transform":row_matrix(IDENTITY)},
                              {"id":4,"component":3,"parent":1,"transform":row_matrix(IDENTITY)},
                              {"id":6,"component":3,"parent":1,"transform":row_matrix(ROTATED)}],
               "params":[{"name":"width","expr":"5 mm","unit":"mm","model":False}],
               "features":[{"id":5,"component":3,"type":"extrude"}]}
        def save():
            with ZipFile(path,"w") as archive:
                archive.writestr("document.json",json.dumps(doc))
    else:
        path = tmp_path / "model.mitcad"
        doc = {"format":"mitcad","version":2,
               "components":[{"uid":"C2","name":"Clamp"},{"uid":"C3","name":"Jaw"}],
               "occurrences":[{"uid":"O2","component":"C2","parent":"C0"},
                              {"uid":"O3","component":"C3","parent":"C2"},
                              {"uid":"O4","component":"C3","parent":"C2","transform":ROTATED}],
               "parameters":[{"name":"width","expression":"5 mm","unit":"mm"},
                             {"name":"d1","expression":"4 mm","unit":"mm","owner":"F1"}],
               "features":[{"uid":"F1","component":"C3","type":"extrude"}]}
        def save():
            path.write_text(json.dumps(doc),encoding="utf-8")
    save()
    original = read_native(path,cad)
    assert not structure_errors(original,expected)
    changed = deepcopy(original)
    changed["parameters"][0]["expression"] = "6 mm"
    edit = SimpleNamespace(name="width",value="6 mm",operation="parameter")
    assert not structure_errors(changed,expected,(edit,))
    assert not identity_errors(original,changed)
    changed["occurrences"][-1]["transform"] = IDENTITY
    assert structure_errors(changed,expected,(edit,))
    assert identity_errors(original,changed)
    duplicate = deepcopy(original)
    duplicate["components"].append({"id":"new","name":"Jaw copy"})
    duplicate["occurrences"][-1]["component"] = "new"
    assert structure_errors(duplicate,expected)
    changed = deepcopy(original)
    changed["features"][0]["id"] = "new"
    assert identity_errors(original,changed)
    assert structure_errors(original,expected,(edit,))


def test_fixed_component_with_nonidentity_root():
    """Check fixed hardware with a cabinet-facing root and no user parameters."""
    transform=((1,0,0,0),(0,0,-1,7.25),(0,1,0,159.855))
    expected=NativeAssembly("Hub75Panel",(),(),transform,(("box",1),("loft",0)))
    data={"components":[{"id":1,"name":"Hub75Panel"}],"root_id":0,
          "occurrences":[{"id":2,"component":1,"parent":0,"transform":transform}],
          "features":[{"id":3,"component":1,"type":"box"}],"parameters":[]}
    assert not structure_errors(data,expected)
    wrong=deepcopy(data)
    wrong["occurrences"][0]["transform"]=IDENTITY
    assert structure_errors(wrong,expected)
    wrong=deepcopy(data)
    wrong["parameters"].append({"name":"width","expression":"159.7 mm","unit":"mm"})
    assert structure_errors(wrong,expected)
    wrong=deepcopy(data)
    wrong["features"]=[]
    assert structure_errors(wrong,expected)

def test_native_feature_counts_distinguish_holes_and_cuts():
    """A cylinder cut is not proof of a native Hole feature."""
    expected=NativeAssembly("Panel",(),(),feature_counts=(("hole",1),("loft",0)))
    data={"components":[{"id":1,"name":"Panel"}],"root_id":0,
          "occurrences":[{"id":2,"component":1,"parent":0,"transform":IDENTITY}],
          "features":[{"id":3,"component":1,"type":"hole"}],"parameters":[]}
    assert not structure_errors(data,expected)
    data["features"][0]["type"]="cylinder"
    assert structure_errors(data,expected)

def test_solidcraft_row_vector_matrix():
    """Actual Basic document uses a translated and rotated row-vector transform."""
    raw=((1,0,0,0),(0,0,1,0),(0,-1,0,0),(0,7.25,159.855,1))
    expected=((1,0,0,0),(0,0,-1,7.25),(0,1,0,159.855))
    assert matrix(raw,row_vectors=True)==expected
    with pytest.raises(ValueError):
        matrix(raw)
    with pytest.raises(ValueError):
        matrix(((1,0,0,0),(0,0,1,1),(0,-1,0,0),(0,7.25,159.855,1)),row_vectors=True)
