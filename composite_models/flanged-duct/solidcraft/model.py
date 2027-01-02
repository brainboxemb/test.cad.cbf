"""Hollow tapered duct with mounting flanges and two bolt grids."""
from cbf import Box, Cylinder, Plane, Rectangle, Rectangular, Sketch

with Sketch(Plane.XY) as outer_base:
    Rectangle(60, 40)
with Sketch(Plane.XY.offset(30)) as outer_tip:
    Rectangle(40, 20)
with Sketch(Plane.XY) as inner_base:
    Rectangle(56, 36)
with Sketch(Plane.XY.offset(30)) as inner_tip:
    Rectangle(36, 16)

duct = outer_base.loft(outer_tip) - inner_base.loft(inner_tip)

base = Box(70, 50, 4).move(z=-2) - Box(56, 36, 6).move(z=-2)
tip = Box(50, 30, 4).move(z=32) - Box(36, 16, 6).move(z=32)
base_hole = Cylinder(d=4, h=8).move(x=-32, y=-22, z=-2)
tip_hole = Cylinder(d=4, h=8).move(x=-22, y=-12, z=32)
base = base - base_hole.pattern(Rectangular(2, 2, x=64, y=44))
tip = tip - tip_hole.pattern(Rectangular(2, 2, x=44, y=24))
model = duct + base + tip
