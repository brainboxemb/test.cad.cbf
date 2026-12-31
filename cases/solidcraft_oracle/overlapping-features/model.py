"""Upstream SolidCraft regression: overlapping features."""
from cbf import Circle, Circular, Parameter, Plane, Rectangle, Rectangular, Sketch

ring_radius_mm = Parameter(25)
with Sketch(Plane.XY) as stock:
    Rectangle(100,100)
plate = stock.extrude(5)
with Sketch(Plane.XY) as first:
    Circle(d=10).at(x=-30,y=-30)
hole = first.extrude(through_all=True)
plate = (plate-hole).pattern(hole,Rectangular(5,5,x=15,y=15))
with Sketch(Plane.XY) as second:
    Circle(d=10).at(x=ring_radius_mm)
hole = second.extrude(through_all=True)
model = (plate-hole).pattern(hole,Circular(8))
