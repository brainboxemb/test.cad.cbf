"""Original side-guide frame immediately before its final all-edge fillet."""
from cbf import Outline, Plane, Rectangle, Sketch

# Original catalog hooked cross-section, with 4 mm raised rail extensions.
left = [
    (-33.2, -3.2), (-27, -3.2), (-26, -1.7), (-26, -0.2),
    (-30.2, -0.2), (-30.2, 2.7), (-30, 3.2), (-30, 4.7),
    (-30.2, 5.2), (-30.2, 10),
]
right = [(-x, z) for x, z in reversed(left)]
points = left + right + [
    (33.2, 7), (37.2, 7), (37.2, 15), (33.2, 15),
    (33.2, 13), (-33.2, 13), (-33.2, 15),
    (-37.2, 15), (-37.2, 7), (-33.2, 7),
]


def outline(points):
    """Draw one closed polygon in the current sketch."""
    path = Outline(*points[0])
    for point in points[1:]:
        path.line_to(*point)
    path.close()


with Sketch(Plane.XZ) as section:
    outline(points)
frame = section.extrude(56, centered=True)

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
frame = frame - openings.extrude(4)

with Sketch(Plane.XY.offset(-4.2)) as pads:
    Rectangle(90, 12)
    Rectangle(90, 18).at(y=23)
    Rectangle(90, 18).at(y=-23)
frame = frame - pads.extrude(11.2)

# Two longitudinal dovetail sockets, preserving the original flank slope.
groove = [(34.2, 8.6), (38.2, 11 - 1.4 + 1/3),
          (38.2, 11 + 1.4 - 1/3), (34.2, 13.4)]
with Sketch(Plane.XZ) as guides:
    outline(groove)
    outline([(-x, z) for x, z in reversed(groove)])
model = frame - guides.extrude(58, centered=True)
