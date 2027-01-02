"""Alternative top guide: direct loft features with editable native patterns."""
from cbf import Box, Component, Edges, Linear, Outline, Parameter, Plane, Rectangle, Sketch, Text, Type, cadmath

dovetail_count = Parameter(3, Type.COUNT)
dovetail_draft_ratio = Parameter(0.1, Type.RATIO)
dovetail_edge_land_mm = Parameter(0.5)

def outline(points, radius=None, names=None):
    """Draw a closed section; optionally round each vertex in the sketch."""
    path = Outline(*points[0])
    names = names or [None] * len(points)
    for point, name in zip(points[1:], names[:-1]):
        path.line_to(*point, radius=radius, name=name)
    path.close(radius=radius, name=names[-1])

def build_jaw():
    """Round the retaining arm, join drafted keys, then trim the acrylic seat."""
    with Sketch(Plane.XZ) as profile:
        outline([(30.2,13),(33.2,13),(33.2,18.2),(28,18.2),
                 (28,16.2),(30.2,16.2)])
    blank = profile.extrude(54, centered=True)
    arm = blank.fillet(0.2, Edges.around(blank.side),
                       Edges.around(blank.top), Edges.around(blank.bottom))
    neck = 2 + 0.5*(1+dovetail_edge_land_mm)
    shoulder = 13 - 1.5*dovetail_edge_land_mm
    foot = neck + 0.5*(shoulder-10.2)
    y = -20
    with Sketch(Plane.YZ.offset(33.2)) as outer:
        outline([(y-foot,10.2),(y+foot,10.2),(y+neck,shoulder),
                 (y+neck,13.5),(y-neck,13.5),(y-neck,shoulder)])
    d = 9.2*dovetail_draft_ratio
    inner_neck = neck+d
    inner_shoulder = shoulder+2*d*(1.25**0.5-1)
    inner_foot = foot+d*1.25**0.5
    with Sketch(Plane.YZ.offset(24)) as inner:
        outline([(y-inner_foot,10.2),(y+inner_foot,10.2),
                 (y+inner_neck,inner_shoulder),(y+inner_neck,13.5),
                 (y-inner_neck,13.5),(y-inner_neck,inner_shoulder)])
    key = outer.loft(inner)
    arm = (arm + key).pattern(key, Linear(dovetail_count,y=40/(dovetail_count-1)))
    with Sketch(Plane.XY.offset(13)) as trim:
        Rectangle(30.2,54).at(x=15.1)
    return arm - trim.extrude(3)

model = build_jaw()
