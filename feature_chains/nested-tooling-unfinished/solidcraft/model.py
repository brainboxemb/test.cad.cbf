"""The nested pattern before the final bottom-rim selection."""
from cbf import Box, Cylinder, Edges, Linear

plate = Box(100, 80, 12)
hole = Cylinder(d=8, h=20).move(x=-35, y=-25)
finished = (plate - hole).chamfer(1, Edges.between(plate.top, hole.side))
row = finished.pattern([hole, finished], Linear(4, x=20, skip=[1]))
model = row.pattern(row, Linear(3, y=25, skip=[1]))
