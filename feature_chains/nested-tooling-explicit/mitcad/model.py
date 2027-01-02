"""The same six finished holes made without a pattern."""
from cbf import Box, Cylinder, Edges

plate = Box(100, 80, 12)
model = plate
for y in (-25, 25):
    for x in (-35, 5, 25):
        hole = Cylinder(d=8, h=20).move(x=x, y=y)
        model = model - hole
        model = model.chamfer(1, Edges.between(plate.top, hole.side))
        model = model.chamfer(0.5, Edges.between(plate.bottom, hole.side))
