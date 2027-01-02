"""Independently placed cutters and their two chamfers; no pattern."""
from cbf import Box, Cylinder, Edges

plate = Box(100, 80, 12)
model = plate
for x in (-35, 5, 25):
    hole = Cylinder(d=8, h=20).move(x=x, y=-25)
    model = model - hole
    model = model.chamfer(1, Edges.between(plate.top, hole.side))
    model = model.chamfer(0.5, Edges.between(plate.bottom, hole.side))
