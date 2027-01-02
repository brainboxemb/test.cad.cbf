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

def build_frame():
    """Round the hooked blank, open the X and cut both rows of drafted sockets."""
    left = [(-33.2,-3.2),(-27,-3.2),(-26,-1.7),(-26,-0.2),
            (-30.2,-0.2),(-30.2,2.7),(-30,3.2),(-30,4.7),
            (-30.2,5.2),(-30.2,10)]
    points = left + [(-x,z) for x,z in reversed(left)] + [(33.2,13),(-33.2,13)]
    with Sketch(Plane.XZ) as profile:
        outline(points)
    blank = profile.extrude(56, centered=True)
    body = blank.fillet(0.2, Edges.around(blank.side),
                        Edges.around(blank.top), Edges.around(blank.bottom))

    tip = 3 * 2**0.5
    side = [(tip,0),(10,-7),(24,-7),(24,7),(10,7)]
    end = [(0,tip),(10,13),(24,13),(24,29),(-24,29),(-24,13),(-10,13)]
    with Sketch(Plane.XY.offset(10)) as openings:
        for points in (side,[(-x,y) for x,y in reversed(side)],
                       end,[(x,-y) for x,y in reversed(end)]):
            outline(points, radius=0.2)
    body = body - openings.extrude(4)
    with Sketch(Plane.XY.offset(-4.2)) as pads:
        Rectangle(70,12)
        Rectangle(70,18).at(y=-23)
        Rectangle(70,18).at(y=23)
    body = body - pads.extrude(11.2)

    # Each loft is one direct cut. Repeat the two cut features instead of
    # repeating a separate body modified by a draft.
    layout = Linear(dovetail_count, y=40/(dovetail_count-1))
    y = -20
    for sign in (-1,1):
        with Sketch(Plane.YZ.offset(sign*34.2)) as outer:
            outline([(y-4.15,9.9),(y+4.15,9.9),(y+2.1,14),(y-2.1,14)])
        delta = 12.2*dovetail_draft_ratio*1.25**0.5
        with Sketch(Plane.YZ.offset(sign*22)) as inner:
            outline([(y-4.15-delta,9.9),(y+4.15+delta,9.9),
                     (y+2.1+delta,14),(y-2.1-delta,14)])
        socket = outer.loft(inner)
        body = (body - socket).pattern(socket, layout)

    # The top relief is a separate cut with a vertical land.
    a = 2.1 + (1 + dovetail_edge_land_mm)*0.5
    b = a + 12.2*dovetail_draft_ratio*1.25**0.5
    right = [(34.2,-20-a),(34.2,-20+a),(22,-20+b),(22,-20-b)]
    with Sketch(Plane.XY.offset(13-dovetail_edge_land_mm)) as profile:
        outline(right)
        outline([(-x,y) for x,y in reversed(right)])
    relief = profile.extrude(1+dovetail_edge_land_mm)
    return (body - relief).pattern(relief, layout)

model = build_frame()
