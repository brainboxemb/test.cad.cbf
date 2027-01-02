"""A native rounded rectangle with a finished upper perimeter."""
from cbf import Edges, Parameter, Plane, Rectangle, Sketch

radius = Parameter(10)
with Sketch(Plane.XY) as profile:
    Rectangle(80, 40, radius=radius)

plate = profile.extrude(10)
model = plate.chamfer(1, Edges.between(plate.top, plate.side))
