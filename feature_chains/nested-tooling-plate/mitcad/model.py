"""Repeat a finished hole row and finish all retained bottom rims afterwards."""
from cbf import Box, Cylinder, Edges, Linear

plate = Box(100, 80, 12)
hole = Cylinder(d=8, h=20).move(x=-35, y=-25)
drilled = plate - hole
finished = drilled.chamfer(1, Edges.between(plate.top, hole.side))
row = finished.pattern([hole, finished], Linear(4, x=20, skip=[1]))
grid = row.pattern(row, Linear(3, y=25, skip=[1]))
model = grid.chamfer(0.5, Edges.between(plate.bottom, hole.side))
