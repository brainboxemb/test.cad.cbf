"""Sixteen individually joined and rounded pins, without a feature pattern."""
from cbf import Box, Cylinder, Edges

base = Box(80, 60, 6)
model = base
for x in (-24, -8, 8, 24):
    for y in (-21, -7, 7, 21):
        pin = Cylinder(d=6, h=20).move(x=x, y=y, z=11)
        model = model + pin
        model = model.fillet(1, Edges.between(base.top, pin.side))
