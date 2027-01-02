"""Repeat the cut alone and select both sets of rims afterwards."""
from cbf import Box, Cylinder, Edges, Linear

plate = Box(100, 80, 12)
hole = Cylinder(d=8, h=20).move(x=-35, y=-25)
row = (plate - hole).pattern(hole, Linear(4, x=20, skip=[1]))
finished = row.chamfer(1, Edges.between(plate.top, hole.side))
model = finished.chamfer(0.5, Edges.between(plate.bottom, hole.side))
