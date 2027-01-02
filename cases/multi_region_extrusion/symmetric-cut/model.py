"""Cut the entire sketch of three half-embedded grooves."""

from cbf import Box, Circle, Parameter, Plane, Sketch

diameter_mm = Parameter(4)
length_mm = Parameter(40)

with Sketch(Plane.XZ) as ribs:
    Circle(d=diameter_mm).at(x=-20, y=-8)
    Circle(d=diameter_mm).at(x=-20, y=0)
    Circle(d=diameter_mm).at(x=-20, y=8)

body = Box(40, 60, 30)
model = body - ribs.extrude(length_mm, centered=True)
