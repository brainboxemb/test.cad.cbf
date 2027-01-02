"""Original side-guide frame, including the final radius on all surviving edges."""
from cbf import Edges, Outline, Parameter, Plane, Rectangle, Sketch

rail_extension_mm = Parameter(4)
fillet_radius_mm = Parameter(0.2)
mouth = 33.2 + rail_extension_mm

# Original catalog hooked cross-section, with 4 mm raised rail extensions.
left = [
    (-33.2, -3.2), (-27, -3.2), (-26, -1.7), (-26, -0.2),
    (-30.2, -0.2), (-30.2, 2.7), (-30, 3.2), (-30, 4.7),
    (-30.2, 5.2), (-30.2, 10),
]
right = [(-x, z) for x, z in reversed(left)]
points = left + right + [
    (33.2, 7), (mouth, 7), (mouth, 15), (33.2, 15),
    (33.2, 13), (-33.2, 13), (-33.2, 15),
    (-mouth, 15), (-mouth, 7), (-33.2, 7),
]


def outline(points):
    """Draw one closed polygon in the current sketch."""
    path = Outline(*points[0])
    for point in points[1:]:
        path.line_to(*point)
    path.close()


with Sketch(Plane.XZ) as section:
    outline(points)
blank = section.extrude(56, centered=True)

# Retain the original X brace and four retaining pads.
tip = 3 * 2**0.5
side = [(tip, 0), (10, -7), (24, -7), (24, 7), (10, 7)]
end = [(0, tip), (10, 13), (24, 13), (24, 29),
       (-24, 29), (-24, 13), (-10, 13)]
with Sketch(Plane.XY.offset(10)) as openings:
    outline(side)
    outline([(-x, y) for x, y in reversed(side)])
    outline(end)
    outline([(x, -y) for x, y in reversed(end)])
windows = openings.extrude(4)
frame = blank - windows

with Sketch(Plane.XY.offset(-4.2)) as pads:
    Rectangle(90, 12)
    Rectangle(90, 18).at(y=23)
    Rectangle(90, 18).at(y=-23)
pad_tool = pads.extrude(11.2)
frame = frame - pad_tool

# Two longitudinal dovetail sockets, preserving the original flank slope.
groove = [(mouth - 3, 8.6), (mouth + 1, 11 - 1.4 + 1/3),
          (mouth + 1, 11 + 1.4 - 1/3), (mouth - 3, 13.4)]
with Sketch(Plane.XZ) as guides:
    outline(groove)
    outline([(-x, z) for x, z in reversed(groove)])
guide_tool = guides.extrude(58, centered=True)
frame = frame - guide_tool

# The original model calls Edges.ALL. Collect the boundary edges of every
# surviving original and cutter face instead, in a single native operation.
# The pad cutter's upper cap is inside the frame; all other cutter caps
# are outside the remaining solid or coincident with an open surface.
model = frame.fillet(
    fillet_radius_mm,
    Edges.around(blank.side),
    Edges.around(blank.top),
    Edges.around(blank.bottom),
    Edges.around(windows.side),
    Edges.around(pad_tool.side),
    Edges.around(pad_tool.top),
    Edges.around(guide_tool.side),
)

