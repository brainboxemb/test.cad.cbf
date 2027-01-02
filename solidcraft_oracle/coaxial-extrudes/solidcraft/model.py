"""Upstream SolidCraft regression: coaxial extrudes."""
from cbf import Circle, Parameter, Plane, Sketch

offset_mm = Parameter(20)
with Sketch(Plane.XY) as first:
    Circle(d=20)
with Sketch(Plane.XY.offset(offset_mm)) as second:
    Circle(d=20)
model = first.extrude(30) + second.extrude(30)
