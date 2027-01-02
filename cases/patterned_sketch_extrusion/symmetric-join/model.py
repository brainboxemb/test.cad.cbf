"""Apply one linked circle pattern as a symmetric join."""

from cbf import Box, Circle, Linear, Parameter, Plane, Sketch

diameter_mm = Parameter(4)
length_mm = Parameter(40)
pitch_mm = Parameter(8)

with Sketch(Plane.XZ) as ribs:
    Circle(d=diameter_mm).at(x=-20).pattern(
        Linear(3, y=pitch_mm, centered=True)
    )

stock = Box(40, 60, 40)
model = stock + ribs.extrude(length_mm, centered=True)
