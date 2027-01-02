"""Original separate X bridge with four vertical dovetails and final edge rounds."""
from cbf import Edges, Outline, Parameter, Plane, Sketch

fillet_radius_mm = Parameter(0.2)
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
model = bridge.fillet(fillet_radius_mm, Edges.around(bridge.side),
                      Edges.around(bridge.top), Edges.around(bridge.bottom))
