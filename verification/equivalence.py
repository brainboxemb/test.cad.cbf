"""Compare the material of two existing STEP exports, independently of CBF.

This check is not a replacement for analytic expectations. Two models can
agree with one another and still be wrong. Both directional differences are
measured, so equal-volume but displaced material cannot pass.
"""

import json
from pathlib import Path

TOLERANCE_MM3 = 0.02
CADS = ("solidcraft", "mitcad")


def definitions():
    """Read the selected pairs of checked-in scenarios and exported states."""
    return json.loads(Path(__file__).with_name("comparisons.json").read_text(encoding="utf-8"))


def read_one(path):
    """Read a valid single-solid STEP. Assemblies need a separate comparison method."""
    from OCP.BRepCheck import BRepCheck_Analyzer
    from OCP.IFSelect import IFSelect_RetDone
    from OCP.STEPControl import STEPControl_Reader
    from OCP.TopAbs import TopAbs_SOLID
    from OCP.TopExp import TopExp_Explorer
    from OCP.TopoDS import TopoDS

    reader = STEPControl_Reader()
    if reader.ReadFile(str(path)) != IFSelect_RetDone or not reader.TransferRoots():
        raise ValueError(f"Cannot read STEP: {path}")
    explorer = TopExp_Explorer(reader.OneShape(), TopAbs_SOLID)
    if not explorer.More():
        raise ValueError(f"No solid in {path}")
    solid = TopoDS.Solid_s(explorer.Current())
    explorer.Next()
    if explorer.More():
        raise ValueError(f"More than one solid in {path}")
    if not BRepCheck_Analyzer(solid).IsValid():
        raise ValueError(f"Invalid solid in {path}")
    return solid


def difference_volume(left, right):
    """Measure solid material in left but not right, using adaptive integration."""
    from OCP.BRepAlgoAPI import BRepAlgoAPI_Cut
    from OCP.BRepCheck import BRepCheck_Analyzer
    from OCP.BRepGProp import BRepGProp
    from OCP.GProp import GProp_GProps
    from OCP.TopAbs import TopAbs_SOLID
    from OCP.TopExp import TopExp_Explorer
    from OCP.TopoDS import TopoDS

    cut = BRepAlgoAPI_Cut(left, right)
    cut.Build()
    if not cut.IsDone() or cut.Shape().IsNull():
        raise ValueError("OpenCascade could not compute a material difference")
    explorer = TopExp_Explorer(cut.Shape(), TopAbs_SOLID)
    total = 0.0
    while explorer.More():
        solid = TopoDS.Solid_s(explorer.Current())
        if not BRepCheck_Analyzer(solid).IsValid():
            raise ValueError("OpenCascade produced an invalid difference solid")
        props = GProp_GProps()
        BRepGProp.VolumeProperties_s(solid, props, 1e-10, True, False)
        total += abs(props.Mass())
        explorer.Next()
    return total


def translated(shape, xyz):
    """Apply the documented reference datum shift, without changing source STEP."""
    from OCP.gp import gp_Trsf, gp_Vec
    from OCP.TopLoc import TopLoc_Location

    transform = gp_Trsf()
    transform.SetTranslation(gp_Vec(*xyz))
    return shape.Moved(TopLoc_Location(transform))


def compare(left, right, tolerance=TOLERANCE_MM3, *, left_translation=(0, 0, 0),
            right_translation=(0, 0, 0)):
    """Report the non-common material, not simply a difference in total volumes."""
    a = translated(read_one(left), left_translation)
    b = translated(read_one(right), right_translation)
    a_only, b_only = difference_volume(a, b), difference_volume(b, a)
    total = a_only + b_only
    return {
        "status": "equal" if total <= tolerance else "different",
        "left_only_mm3": a_only,
        "right_only_mm3": b_only,
        "difference_mm3": total,
        "tolerance_mm3": tolerance,
    }


def endpoint(results, spec, cad):
    """Describe an exported model or edit state and its raw CAD result."""
    if "reference" in spec:
        path = Path(__file__).resolve().parents[1] / spec["reference"]
        return path, {**spec, "backend": "reference", "file": path.name,
                      "raw_status": "retained_reference"}
    folder = results / cad / spec["case"]
    path = folder / spec["file"]
    result_file = folder / "result.json"
    status = "missing"
    if result_file.is_file():
        status = json.loads(result_file.read_text(encoding="utf-8")).get("status", "missing")
    return path, {**spec, "backend": cad, "raw_status": status}


def evaluate(results, selected=None, cads=CADS):
    """Run each pair on available exports; missing or invalid data never passes."""
    rows = []
    for item in definitions():
        endpoints = {item[side]["case"] for side in ("left", "right") if "case" in item[side]}
        if selected is not None and not endpoints <= set(selected):
            continue
        if item["scope"] == "cross_backend" and not set(CADS) <= set(cads):
            continue
        backends = ((CADS[0], CADS[1]),) if item["scope"] == "cross_backend" else tuple(
            (cad, cad) for cad in cads
        )
        for first, second in backends:
            left, left_info = endpoint(results, item["left"], first)
            right, right_info = endpoint(results, item["right"], second)
            row = {"id": item["id"], "left": left_info, "right": right_info,
                   "tolerance_mm3": item.get("tolerance_mm3", TOLERANCE_MM3)}
            missing = [info for path, info in ((left, left_info), (right, right_info))
                       if not path.is_file()]
            if missing:
                row.update(status="blocked", problem="STEP export missing", missing=missing)
            else:
                try:
                    row.update(compare(left, right, row["tolerance_mm3"],
                                       left_translation=left_info.get("translation_mm", (0, 0, 0)),
                                       right_translation=right_info.get("translation_mm", (0, 0, 0))))
                except Exception as error:
                    row.update(status="error", problem=f"{type(error).__name__}: {error}")
            rows.append(row)
    return rows
