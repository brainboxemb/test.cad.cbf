"""Rounded cover with eighteen native through-cut vents and finished entrances."""
from cbf import Anchor, Axis, Box, Edges, Rectangle, Rectangular, Sketch

plate = Box(120, 80, 4, anchor=Anchor.BOTTOM)
plate = plate.fillet(8, Edges.along(Axis.Z))
with Sketch(plate.top) as vent:
    Rectangle(6, 14).at(x=-39, y=-21)

openings = vent.extrude(through_all=True).pattern(Rectangular(6, 3, x=16, y=22))
model = (plate - openings).chamfer(1, Edges.between(plate.top, openings.side))
