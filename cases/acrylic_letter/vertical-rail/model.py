"""Original inward-insertion rail with hook pads, entry sockets and bridge sockets."""
from cbf import Edges, Outline, Parameter, Plane, Rectangle, Sketch

side_wall_mm = Parameter(5)
fillet_radius_mm = Parameter(0.2)
mouth = 30.2 + side_wall_mm

def outline(points):
    """Draw a closed planar polygon in the current sketch."""
    path = Outline(*points[0])
    for point in points[1:]:
        path.line_to(*point)
    path.close()


with Sketch(Plane.XZ) as profile:
    outline([(mouth,-3.2),(27,-3.2),(26,-1.7),(26,-0.2),(30.2,-0.2),
             (30.2,10),(24,10),(24,13),(30.2,13),(30.2,13.5),(mouth,13.5)])
blank = profile.extrude(56, centered=True)

with Sketch(Plane.XY.offset(-4.2)) as openings:
    Rectangle(90,12)
    Rectangle(90,18).at(y=-23)
    Rectangle(90,18).at(y=23)
pads = openings.extrude(6)
rail = blank - pads

# The inner entry stops 1 mm short of the outer rail wall.
with Sketch(Plane.YZ.offset(23)) as entries:
    for y in (-20,0,20):
        outline([(y-5.88,4.8),(y+5.88,4.8),(y+2,14.5),(y-2,14.5)])
entry = entries.extrude(mouth-1-23)
rail = rail - entry

# A second slot exposes the tooth above the small lower stop.
half = 2.4 + (13.5-6.2)*0.4
with Sketch(Plane.YZ.offset(mouth-1)) as outer_slots:
    for y in (-20,0,20):
        outline([(y-half,6.2),(y+half,6.2),(y+2,14.5),(y-2,14.5)])
visible = outer_slots.extrude(2)
rail = rail - visible

with Sketch(Plane.XY.offset(9.8)) as bridge_slots:
    for y in (-10,10):
        outline([(23.6,y-3.2),(29,y-4.76),(29,y+4.76),(23.6,y+3.2)])
bridge_tool = bridge_slots.extrude(3.4)
rail = rail - bridge_tool

# Collect all surviving source-face boundaries in one native fillet.
model = rail.fillet(
    fillet_radius_mm,
    Edges.around(blank.side), Edges.around(blank.top), Edges.around(blank.bottom),
    Edges.around(pads.side), Edges.around(pads.top),
    Edges.around(entry.side), Edges.around(entry.top),
    Edges.around(visible.side), Edges.around(bridge_tool.side),
)
