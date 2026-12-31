"""Check assembly motion on exported STEP solids without starting CAD."""

import json
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from math import isclose

from OCP.BRepAlgoAPI import BRepAlgoAPI_Common, BRepAlgoAPI_Cut
from OCP.BRepBndLib import BRepBndLib
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeFace
from OCP.BRepCheck import BRepCheck_Analyzer
from OCP.BRepGProp import BRepGProp
from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox, BRepPrimAPI_MakePrism
from OCP.Bnd import Bnd_Box
from OCP.GProp import GProp_GProps
from OCP.IFSelect import IFSelect_RetDone
from OCP.STEPControl import STEPControl_Reader
from OCP.TopAbs import TopAbs_FACE, TopAbs_SOLID
from OCP.TopExp import TopExp_Explorer
from OCP.TopoDS import TopoDS
from OCP.TopLoc import TopLoc_Location
from OCP.TopTools import TopTools_ListOfShape
from OCP.gp import gp_Dir, gp_Pln, gp_Pnt, gp_Trsf, gp_Vec

CLEARANCE_LIMIT = 1e-7
STOP_LIMIT = 0.01


def entities(shape, kind):
    """List subshapes of the given topological type."""
    explorer = TopExp_Explorer(shape, kind)
    while explorer.More():
        yield explorer.Current()
        explorer.Next()


def read_solids(path):
    """Read and validate the placed solids in one STEP export."""
    reader = STEPControl_Reader()
    if reader.ReadFile(str(path)) != IFSelect_RetDone or not reader.TransferRoots():
        raise ValueError(f"Cannot read STEP: {path}")
    solids = [TopoDS.Solid_s(s) for s in entities(reader.OneShape(), TopAbs_SOLID)]
    if not solids or any(not BRepCheck_Analyzer(s).IsValid() for s in solids):
        raise ValueError("Invalid or missing STEP solids")
    return solids


@lru_cache(maxsize=256)
def bounds(shape):
    """Measure exact world bounds; cache the fixed parts during one motion test."""
    box = Bnd_Box()
    BRepBndLib.AddOptimal_s(shape, box, False, False)
    limits = box.Get()
    return limits[:3], limits[3:]


def volume(shape):
    """Measure only valid solids, with adaptive volume integration."""
    total = 0.0
    for solid in entities(shape, TopAbs_SOLID):
        if not BRepCheck_Analyzer(solid).IsValid():
            raise ValueError("Invalid boolean result")
        props = GProp_GProps()
        BRepGProp.VolumeProperties_s(solid, props, 1e-10, True, False)
        total += abs(props.Mass())
    return total


def boolean(operation, left, right):
    """Build the boolean once; propagate kernel failures instead of returning zero."""
    result = operation()
    args, tools = TopTools_ListOfShape(), TopTools_ListOfShape()
    args.Append(left)
    tools.Append(right)
    result.SetArguments(args)
    result.SetTools(tools)
    result.Build()
    if not result.IsDone() or result.Shape().IsNull():
        raise ValueError("OpenCascade boolean operation failed")
    return result.Shape()


def intersection(left, right):
    """Return shared solid material; disjoint or touching boxes need no boolean."""
    a, b = bounds(left), bounds(right)
    if any(min(a[1][k], b[1][k]) <= max(a[0][k], b[0][k]) for k in range(3)):
        return 0.0
    return volume(boolean(BRepAlgoAPI_Common, left, right))


def outside(left, right):
    """Measure material outside a proposed containing solid."""
    return volume(boolean(BRepAlgoAPI_Cut, left, right))


def move(shape, xyz):
    """Translate the actual solid without changing its local geometry."""
    trsf = gp_Trsf()
    trsf.SetTranslation(gp_Vec(*xyz))
    return shape.Moved(TopLoc_Location(trsf))


def identify(solids, parts, tolerance):
    """Match every expected placement once; don't rely on STEP entity order."""
    remaining = [(solid, volume(solid), bounds(solid)) for solid in solids]
    result = {}
    for part in parts:
        matching = [i for i, (_, v, b) in enumerate(remaining)
                    if isclose(v, part.volume, rel_tol=0, abs_tol=tolerance)
                    and all(abs(x-y) <= 1e-4 for a, e in zip(b, part.bounds, strict=True)
                            for x, y in zip(a, e, strict=True))]
        if len(matching) != 1:
            raise ValueError(f"Expected exactly one solid for {part.name}, got {len(matching)}")
        result[part.name] = remaining.pop(matching[0])[0]
    if remaining:
        raise ValueError("Unmatched solids in the assembly")
    return result


def section_prism(shape, axis, sample, start, end):
    """Extrude an actual section to bound a continuous translation.

    The caller must first check the original solid against the zero-travel
    prism. Only then can the extended prism bound intermediate positions.
    """
    def vector(value):
        xyz = [0.0, 0.0, 0.0]
        xyz[axis] = value
        return xyz

    plane = gp_Pln(gp_Pnt(*vector(sample)), gp_Dir(*vector(1)))
    # Bound the face by a square larger than the entire exported solid.
    lo, hi = bounds(shape)
    size = 1 + sum(max(abs(a),abs(b)) for a,b in zip(lo,hi,strict=True))
    face = BRepBuilderAPI_MakeFace(plane, -size, size, -size, size).Face()
    section = boolean(BRepAlgoAPI_Common, shape, face)
    faces = list(entities(section, TopAbs_FACE))
    if len(faces) != 1:
        raise ValueError(f"Expected one planar cross-section, got {len(faces)}")
    placed = move(faces[0], vector(start-sample))
    prism = BRepPrimAPI_MakePrism(placed, gp_Vec(*vector(end-start)), True).Shape()
    if not BRepCheck_Analyzer(prism).IsValid():
        raise ValueError("Invalid section prism")
    return prism


def box(lo, hi):
    """Make an independent rectangular containment envelope."""
    return BRepPrimAPI_MakeBox(gp_Pnt(*lo), gp_Pnt(*hi)).Shape()


def check_motion(path, parts, tolerance, definitions):
    """Measure each declared sample, conservative envelope and positive stop."""
    bounds.cache_clear()
    shapes = identify(read_solids(path), parts, tolerance)
    rows = []

    def record(label, measured, *, minimum=None):
        if minimum is None:
            passed, limit, relation = measured <= CLEARANCE_LIMIT, CLEARANCE_LIMIT, "<="
        else:
            passed, limit, relation = measured > minimum, minimum, ">"
        rows.append({"check":label,"volume_mm3":measured,"relation":relation,
                     "limit_mm3":limit,"passed":passed})

    def sample(moving, fixed, axis, offsets):
        for offset in offsets:
            xyz = [0.0]*3
            xyz[axis] = offset
            shifted = move(shapes[moving], xyz)
            for name in fixed:
                record(f"{moving} {xyz} against {name}", intersection(shifted, shapes[name]))

    def sweep(moving, fixed, initial, swept):
        missing = outside(shapes[moving], initial)
        record(f"{moving} inside initial envelope", missing)
        if missing > CLEARANCE_LIMIT:
            return
        for name in fixed:
            # Even any material outside the initial envelope must fit inside
            # the clearance budget. Don't add two independent tolerances.
            record(f"{moving} continuous envelope against {name}",
                   intersection(swept, shapes[name])+missing)

    for kind,moving,*args in definitions:
        if kind == "sample":
            sample(moving,*args)
        elif kind == "section":
            fixed,axis,center,start,end,travel = args
            initial = section_prism(shapes[moving],axis,center,start,end)
            swept = section_prism(shapes[moving],axis,center,start,end+travel)
            sweep(moving,fixed,initial,swept)
        elif kind == "box":
            fixed,lo,hi,swept_lo,swept_hi = args
            sweep(moving,fixed,box(lo,hi),box(swept_lo,swept_hi))
        elif kind == "stop":
            fixed,xyz = args
            record(f"{moving} restrained by {fixed} at {xyz}",
                   intersection(move(shapes[moving],xyz),shapes[fixed]),minimum=STOP_LIMIT)
        else:
            raise ValueError(f"Unknown motion check: {kind}")
    bounds.cache_clear()
    return rows


def _evaluate_one(task):
    """Keep missing exports and kernel errors distinct from geometric interference."""
    case,cad,variant,folder = task
    from cases.acrylic_letter.motion import checks

    row = {"case":case.id,"backend":cad,"variant":variant,"state":"nominal"}
    path = folder / "model.step"
    result = folder / "result.json"
    row["raw_status"] = json.loads(result.read_text())["status"] if result.is_file() else "missing"
    if not path.is_file():
        return {**row,"status":"blocked","problem":"STEP export missing"}
    try:
        records = check_motion(path,case.parts,case.tolerance,checks(variant))
        return {**row,"status":"passed" if records and all(r["passed"] for r in records)
                else "failed","checks":records}
    except Exception as error:
        return {**row,"status":"error","problem":f"{type(error).__name__}: {error}"}


def evaluate_motion(results, cases, cads=("solidcraft", "mitcad")):
    """Check nominal original assemblies and the editable loft alternative.

    Two independent workers avoid serializing expensive booleans. CAD jobs
    are already finished; no engine is started and scenario counts stay intact.
    """
    from cases.acrylic_letter.motion import CASES

    known = {case.id:case for case in cases}
    tasks = [(known[id],cad,variant,results/cad/id)
             for id,variant in CASES.items() if id in known for cad in cads]
    available = [task for task in tasks if (task[3]/"model.step").is_file()]
    absent = [task for task in tasks if task not in available]
    rows = [_evaluate_one(task) for task in absent]
    if available:
        with ProcessPoolExecutor(max_workers=2) as pool:
            rows.extend(pool.map(_evaluate_one,available))
    return sorted(rows,key=lambda row:(row["case"],row["backend"]))
