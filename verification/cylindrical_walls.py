"""Measure vertical cylindrical STEP walls independently of native CAD topology names."""
from math import pi


def inspect_walls(shape, expected):
    """Match complete cylinders by center, radius, height and total face area.

    The expected tuples are (x, y, radius, lower_z, upper_z), in mm.
    A cylinder may consist of several STEP faces; aggregate their area and
    axial limits. The caller separately checks material on both sides of
    the wall and the blind floor, so an external pin cannot satisfy a bore.
    """
    from OCP.BRepAdaptor import BRepAdaptor_Surface
    from OCP.BRepBndLib import BRepBndLib
    from OCP.BRepGProp import BRepGProp
    from OCP.Bnd import Bnd_Box
    from OCP.GeomAbs import GeomAbs_Cylinder
    from OCP.GProp import GProp_GProps
    from OCP.TopAbs import TopAbs_FACE
    from OCP.TopExp import TopExp_Explorer
    from OCP.TopoDS import TopoDS

    faces = []
    explorer = TopExp_Explorer(shape, TopAbs_FACE)
    while explorer.More():
        face = TopoDS.Face_s(explorer.Current())
        explorer.Next()
        surface = BRepAdaptor_Surface(face)
        if surface.GetType() != GeomAbs_Cylinder:
            continue
        cylinder = surface.Cylinder()
        axis = cylinder.Axis()
        if abs(abs(axis.Direction().Z())-1)>1e-8:
            continue
        center = axis.Location()
        bounds = Bnd_Box()
        BRepBndLib.AddOptimal_s(face,bounds,False,False)
        limits = bounds.Get()
        area = GProp_GProps()
        BRepGProp.SurfaceProperties_s(face,area,1e-10)
        faces.append((center.X(),center.Y(),cylinder.Radius(),limits[2],
                      limits[5],area.Mass()))

    rows = []
    errors = []
    for x,y,radius,lower,upper in expected:
        matches = [f for f in faces if abs(f[0]-x)<=1e-4 and abs(f[1]-y)<=1e-4
                   and abs(f[2]-radius)<=1e-4]
        row = {"expected":[x,y,radius,lower,upper],"faces":len(matches),
               "expected_area_mm2":2*pi*radius*(upper-lower)}
        if not matches:
            errors.append(f"Missing cylindrical wall at ({x}, {y}), radius {radius}")
        else:
            low = min(f[3] for f in matches)
            high = max(f[4] for f in matches)
            area = sum(f[5] for f in matches)
            row.update(z_interval_mm=[low,high],area_mm2=area,
                       centers_and_radii=[f[:3] for f in matches])
            if (abs(low-lower)>1e-4 or abs(high-upper)>1e-4
                    or abs(area-row["expected_area_mm2"])>0.01):
                errors.append(f"Wrong cylindrical wall extent or area: {row}")
        rows.append(row)
    return rows,errors
