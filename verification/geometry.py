"""Read the exported STEP independently of CBF and classify material points."""

from pathlib import Path


def inspect(path: Path, probes, *, assembly=False, cylindrical_walls=()):
    """Return solid count, validity, volume and point states from the STEP file.

    A point on a boundary is not accepted: test points must be safely inside or outside.
    Multiple disconnected solids are treated as the union of their material.
    """
    from OCP.BRepCheck import BRepCheck_Analyzer
    from OCP.BRepClass3d import BRepClass3d_SolidClassifier
    from OCP.BRepGProp import BRepGProp
    from OCP.GProp import GProp_GProps
    from OCP.gp import gp_Pnt
    from OCP.IFSelect import IFSelect_RetDone
    from OCP.STEPControl import STEPControl_Reader
    from OCP.TopAbs import TopAbs_IN, TopAbs_ON, TopAbs_SOLID
    from OCP.TopExp import TopExp_Explorer
    from OCP.TopoDS import TopoDS

    reader = STEPControl_Reader()
    if reader.ReadFile(str(path)) != IFSelect_RetDone or not reader.TransferRoots():
        raise ValueError(f"Cannot read STEP: {path}")
    shape = reader.OneShape()
    explorer = TopExp_Explorer(shape, TopAbs_SOLID)
    solids = []
    while explorer.More():
        solids.append(TopoDS.Solid_s(explorer.Current()))
        explorer.Next()
    if not solids:
        raise ValueError("STEP contains no solids")
    volume = 0.0
    fixed_volume = 0.0
    integration_error = 0.0
    for solid in solids:
        if not BRepCheck_Analyzer(solid).IsValid():
            raise ValueError("STEP contains an invalid solid")
        props = GProp_GProps()
        # Fixed-order integration can mismeasure rational spline surfaces,
        # including a geometrically exact ellipse converted to NURBS.
        # Use the adaptive overload; retain the old measurement as evidence.
        BRepGProp.VolumeProperties_s(solid, props)
        fixed_volume += props.Mass()
        adaptive = GProp_GProps()
        error = BRepGProp.VolumeProperties_s(solid, adaptive, 1e-10, True, False)
        integration_error = max(integration_error, abs(error))
        volume += adaptive.Mass()
    classifiers = [BRepClass3d_SolidClassifier(solid) for solid in solids]
    points = []
    for xyz, expected in probes:
        states = []
        for classifier in classifiers:
            classifier.Perform(gp_Pnt(*xyz), 1e-6)
            states.append(classifier.State())
        actual = True if TopAbs_IN in states else None if TopAbs_ON in states else False
        points.append({"point": xyz, "expected": expected, "actual": actual})
    result = {
        "step_volume": volume,
        "step_fixed_volume": fixed_volume,
        "step_integration_error": integration_error,
        "step_solids": len(solids),
        "points": points,
    }
    if cylindrical_walls:
        from verification.cylindrical_walls import inspect_walls

        result["cylindrical_walls"], result["wall_errors"] = inspect_walls(shape,cylindrical_walls)
    if assembly:
        from verification.assembly import measure_parts, overlaps

        result["step_parts"] = measure_parts(solids)
        result["overlaps"] = overlaps(solids,result["step_parts"])
    return result
