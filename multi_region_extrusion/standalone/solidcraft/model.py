"""Extrude all three regions as separate solid bodies."""

from cbf import Circle, Parameter, Plane, Sketch

diameter_mm = Parameter(4)
length_mm = Parameter(40)

with Sketch(Plane.XZ) as ribs:
    Circle(d=diameter_mm).at(x=-20, y=-8)
    Circle(d=diameter_mm).at(x=-20, y=0)
    Circle(d=diameter_mm).at(x=-20, y=8)

model = ribs.extrude(length_mm, centered=True)
