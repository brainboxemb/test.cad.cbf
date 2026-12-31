"""Check individual placed solids and unintended overlap in an assembly."""

from itertools import combinations
from math import isclose

OVERLAP_TOLERANCE = 1e-7


def part_errors(expected, actual, tolerance, source):
    """Match solids by volume and world bounds, independently of export order.

    Each actual solid can satisfy at most one expected placement. Missing or
    extra solids are errors even if the total volume and outer bounds match.
    """
    remaining = list(actual)
    errors = []
    for part in expected:
        matches = [index for index, row in enumerate(remaining)
                   if isclose(row["volume"],part.volume,rel_tol=0,abs_tol=tolerance)
                   and all(abs(a-b)<=1e-4
                           for measured,wanted in zip(row["bounds"],part.bounds,strict=True)
                           for a,b in zip(measured,wanted,strict=True))]
        if not matches:
            errors.append(f"{source}: no matching solid for {part.name}: "
                          f"{part.volume:.6f} mm³, {part.bounds}")
        else:
            remaining.pop(matches[0])
    if remaining:
        errors.append(f"{source}: unmatched solids: {remaining}")
    return errors


def measure_parts(solids):
    """Return exact geometric bounds and volume for each valid STEP solid."""
    from OCP.Bnd import Bnd_Box
    from OCP.BRepBndLib import BRepBndLib
    from OCP.BRepGProp import BRepGProp
    from OCP.GProp import GProp_GProps

    rows = []
    for solid in solids:
        box = Bnd_Box()
        BRepBndLib.AddOptimal_s(solid,box,False,False)
        limits = box.Get()
        props = GProp_GProps()
        BRepGProp.VolumeProperties_s(solid,props,1e-10,True,False)
        rows.append({"volume":props.Mass(),"bounds":[limits[:3],limits[3:]]})
    return rows


def overlaps(solids, parts):
    """Measure all potentially interfering pairs; touching faces have zero volume."""
    from OCP.BRepAlgoAPI import BRepAlgoAPI_Common
    from OCP.BRepCheck import BRepCheck_Analyzer
    from OCP.BRepGProp import BRepGProp
    from OCP.GProp import GProp_GProps
    from OCP.TopAbs import TopAbs_SOLID
    from OCP.TopExp import TopExp_Explorer

    result = []
    for i,j in combinations(range(len(solids)),2):
        a,b = parts[i]["bounds"],parts[j]["bounds"]
        # Disjoint or merely touching bounding boxes cannot overlap in volume.
        if any(min(a[1][k],b[1][k]) <= max(a[0][k],b[0][k]) for k in range(3)):
            volume = 0.0
        else:
            common = BRepAlgoAPI_Common(solids[i],solids[j])
            common.Build()
            if not common.IsDone() or common.Shape().IsNull():
                raise ValueError(f"Cannot check overlap of STEP solids {i+1} and {j+1}")
            explorer = TopExp_Explorer(common.Shape(),TopAbs_SOLID)
            volume = 0.0
            while explorer.More():
                shape = explorer.Current()
                if not BRepCheck_Analyzer(shape).IsValid():
                    raise ValueError(f"Invalid interference solid for pair {i+1}, {j+1}")
                props = GProp_GProps()
                BRepGProp.VolumeProperties_s(shape,props,1e-10,True,False)
                volume += abs(props.Mass())
                explorer.Next()
        result.append({"first":i+1,"second":j+1,"volume":volume})
    return result


def assembly_errors(expected,result):
    """Check both measurement sources and every unordered STEP pair."""
    if not expected.parts:
        return []
    errors = part_errors(expected.parts,result["measured"]["parts"],
                         expected.tolerance,"native")
    errors += part_errors(expected.parts,result["step_parts"],expected.tolerance,"STEP")
    pairs = result["overlaps"]
    count = len(expected.parts)
    if len(pairs) != count*(count-1)//2:
        errors.append("Incomplete assembly interference check")
    for pair in pairs:
        if pair["volume"] > OVERLAP_TOLERANCE:
            errors.append(f"STEP interference: {pair}")
    return errors
