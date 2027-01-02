"""Original three-tooth retaining jaw with the lower-stop notch and final rounds."""
from cbf import Edges, Outline, Parameter, Plane, Sketch

side_wall_mm = Parameter(5)
fillet_radius_mm = Parameter(0.2)
dovetail_side_clearance_mm = Parameter(0.24)
mouth = 30.2 + side_wall_mm
neck = 2.4 - dovetail_side_clearance_mm
foot = neck + 8.5*0.4
top = neck - 0.7*0.4

def outline(points):
    """Draw a closed planar polygon in the current sketch."""
    path = Outline(*points[0])
    for point in points[1:]:
        path.line_to(*point)
    path.close()


with Sketch(Plane.XZ) as profile:
    outline([(30.2,13.7),(mouth,13.7),(mouth,18.2),(28,18.2),
             (28,16.2),(30.2,16.2)])
blank = profile.extrude(54, centered=True)
jaw = blank
teeth = []
for y in (-20,0,20):
    with Sketch(Plane.YZ.offset(30.2)) as tooth_profile:
        outline([(y-foot,5),(y+foot,5),(y+top,14.2),(y-top,14.2)])
    tooth = tooth_profile.extrude(side_wall_mm)
    teeth.append(tooth)
    jaw = jaw + tooth

with Sketch(Plane.XZ) as notch:
    outline([(mouth-1.2,4),(mouth+1,4),(mouth+1,6.4),(mouth-1.2,6.4)])
notch_tool = notch.extrude(58, centered=True)
jaw = jaw - notch_tool

model = jaw.fillet(
    fillet_radius_mm,
    Edges.around(blank.side), Edges.around(blank.top), Edges.around(blank.bottom),
    *(Edges.around(tooth.side) for tooth in teeth),
    Edges.around(notch_tool.side),
)
