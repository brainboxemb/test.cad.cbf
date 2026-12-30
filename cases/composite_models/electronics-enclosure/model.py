"""Rounded shell with two bored standoffs and a connector opening."""
from cbf import Anchor, Axis, Box, Cylinder, Edges, Linear, this

housing = Box(80, 50, 30, anchor=Anchor.BOTTOM)
housing = housing.fillet(6, Edges.along(Axis.Z))
tray = housing.shell(2, open=this.top)
post = Cylinder(d=7, h=12).move(x=-30, y=-15, z=8)
posts = post.pattern(Linear(2, x=60, y=30))
bore = Cylinder(d=2.5, h=12).move(x=-30, y=-15, z=8)
bores = bore.pattern(Linear(2, x=60, y=30))
connector = Box(8, 16, 8).move(x=40, z=15)
model = tray + posts - bores - connector
