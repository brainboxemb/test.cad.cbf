"""Original MFT rail corner insert; insert-mirrored geometry route."""
from cbf import Edges, Outline, Parameter, Plane, Sketch

outer_radius_mm = Parameter(18)
body_height_mm = Parameter(26.6)
notch_entry_mm = Parameter(3.2)
notch_length_mm = Parameter(10)
notch_radius_mm = Parameter(1.2)
lip_height_mm = Parameter(17.5)
lug_height_mm = Parameter(12)
lip_root_fillet_mm = Parameter(0.8)

# Original bottom-origin quarter circle and semicircular diagonal relief.
diagonal = 2**-0.5
e = notch_entry_mm * diagonal
end = (notch_entry_mm + notch_length_mm) * diagonal
r = notch_radius_mm * diagonal
outer = outer_radius_mm
with Sketch(Plane.XY) as outline:
    (Outline(-outer, 0).line_to(-2*e, 0, name="rail_x")
     .line_to(-e-r, -e+r).line_to(-end-r, -end+r)
     .arc_to(-end+r, -end-r, through=(-end-r, -end-r), name="notch")
     .line_to(-e+r, -e-r).line_to(0, -2*e)
     .line_to(0, -outer, name="rail_y")
     .arc_to(-outer, 0, through=(-outer*diagonal, -outer*diagonal), name="outside")
     .close())
core = outline.extrude(body_height_mm)


def clip(points, names, height, reflected=False):
    """Draw the original lip or lug, in either perpendicular rail interface."""
    if reflected:
        points = [(y,x) for x,y in points]
    with Sketch(Plane.XY.offset((body_height_mm-height)/2)) as profile:
        path = Outline(*points[0])
        for point, name in zip(points[1:], names[:-1]):
            path.line_to(*point, name=name)
        path.close(name=names[-1])
    return profile.extrude(height)


lip_points = [(-1,-16.5),(4.5,-16.5),(5.5,-15.5),(5.5,-13.3),(-1,-13.3)]
lip_names = ("outer","lead_in","end","inner","overlap")
lug_points = [(0.5,-16),(0.5,-18.25),(3.3,-18.25),(4.5,-16.5),(4.5,-16)]
lug_names = ("root","outer","bevel","end","inner")
lip_y = clip(lip_points, lip_names, lip_height_mm)
lug_y = clip(lug_points, lug_names, lug_height_mm)
lip_x = lip_y.copy().rotate(z=-45).mirror(Plane.XZ).rotate(z=45)
lug_x = lug_y.copy().rotate(z=-45).mirror(Plane.XZ).rotate(z=45)
body = core + lip_y + lip_x + lug_y + lug_x
model = body.fillet(lip_root_fillet_mm,
                    Edges.between(core.face("rail_y"), lip_y.face("inner")),
                    Edges.between(core.face("rail_x"), lip_x.face("inner")))
