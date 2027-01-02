"""Original seven-solid inward-insertion clamp with linked rail and jaw occurrences."""
from cbf import Box, Component, Edges, Outline, Parameter, Plane, Rectangle, Sketch, Text

side_wall_mm = Parameter(5)
fillet_radius_mm = Parameter(0.2)
dovetail_side_clearance_mm = Parameter(0.24)

def build_rail():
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
    return rail.fillet(
        fillet_radius_mm,
        Edges.around(blank.side), Edges.around(blank.top), Edges.around(blank.bottom),
        Edges.around(pads.side), Edges.around(pads.top),
        Edges.around(entry.side), Edges.around(entry.top),
        Edges.around(visible.side), Edges.around(bridge_tool.side),
    )

def build_jaw():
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

    return jaw.fillet(
        fillet_radius_mm,
        Edges.around(blank.side), Edges.around(blank.top), Edges.around(blank.bottom),
        *(Edges.around(tooth.side) for tooth in teeth),
        Edges.around(notch_tool.side),
    )

def build_bridge():
    def outline(points):
        """Draw a closed planar polygon in the current sketch."""
        path = Outline(*points[0])
        for point in points[1:]:
            path.line_to(*point)
        path.close()


    tip = 3 * 2**0.5
    quadrant = [(tip,0),(10,7),(23.8,7),(28.8,5.5),(28.8,14.5),
                (23.8,13),(10,13),(0,tip)]
    upper = quadrant + [(-x,y) for x,y in reversed(quadrant[:-1])]
    points = upper + [(x,-y) for x,y in reversed(upper[1:-1])]

    with Sketch(Plane.XY.offset(10)) as profile:
        outline(points)
    bridge = profile.extrude(3)
    return bridge.fillet(fillet_radius_mm, Edges.around(bridge.side),
                          Edges.around(bridge.top), Edges.around(bridge.bottom))

with Component("Vertical Side Dovetail Clamp") as model:
    with Component("Rail", color="#50545B") as rail:
        build_rail()
    rail.copy().rotate(z=180)
    with Component("Center Bridge", color="#737A82"):
        build_bridge()
    with Component("Jaw", color="#287CBA") as jaw:
        build_jaw()
    jaw.copy().rotate(z=180)
    with Component("Wooden Slat", color="#C79B65"):
        Box(60,100,10).at(z=5)
    with Component("Acrylic Character", color="#D8E9F0"):
        with Sketch(Plane.XY.offset(13)) as profile:
            Text("H",height=60,font="DejaVu Sans",bold=True).rotate(90)
        profile.extrude(3)
