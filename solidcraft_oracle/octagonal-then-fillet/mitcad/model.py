"""Upstream SolidCraft regression: octagonal then fillet."""
from cbf import Edges, Outline, Parameter, Plane, Sketch

round_radius_mm = Parameter(2)
with Sketch(Plane.XY) as octagon:
    (Outline(5,0).line_to(35,0).line_to(40,5)
     .line_to(40,25).line_to(35,30).line_to(5,30)
     .line_to(0,25).line_to(0,5).close())
stock = octagon.extrude(20)
model = stock.fillet(round_radius_mm,Edges.around(stock.top))
