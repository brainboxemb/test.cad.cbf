"""Mounting link with raised slot rim and a bored bearing tower."""
from cbf import Cylinder, Plane, Sketch, Slot

with Sketch(Plane.XY) as base_outline:
    Slot(52, 20).at(x=16)

base = base_outline.extrude(8)
tower = Cylinder(d=20, h=12).move(x=32, z=14)

with Sketch(Plane.XY.offset(8)) as rim_outline:
    Slot(24, 10).at(x=7)

rim = rim_outline.extrude(3)
with Sketch(Plane.XY) as slot_outline:
    Slot(20, 6).at(x=7)

slot = slot_outline.extrude(through_all=True)
bore = Cylinder(d=14, h=40).move(x=32, z=10)
model = (base + tower + rim - bore) - slot
