"""Upstream SolidCraft regression: chamfer then fillet."""
from cbf import Anchor, Axis, Box, Edges, Parameter

round_radius_mm = Parameter(2)
stock = Box(40,30,20,anchor=Anchor.BOTTOM).at(x=20,y=15)
beveled = stock.chamfer(5,Edges.along(Axis.Z,of=stock))
model = beveled.fillet(round_radius_mm,Edges.around(stock.top))
