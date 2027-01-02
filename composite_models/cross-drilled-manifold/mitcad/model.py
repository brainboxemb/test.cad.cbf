"""Intersecting passages, stepped mounting bores and two finished port entrances."""
from cbf import Axis, Box, Cylinder, Edges, Linear, Rectangular

stock = Box(70, 50, 30)
main = Cylinder(d=12, h=80, axis=Axis.X)
cross = Cylinder(d=12, h=60, axis=Axis.Y)
port = Cylinder(d=12, h=20).move(x=-22, z=10)
ports = port.pattern(Linear(2, x=44))
mount = Cylinder(d=5, h=40).move(x=-28, y=-18)
counter = Cylinder(d=10, h=10).move(x=-28, y=-18, z=15)
layout = Rectangular(2, 2, x=56, y=36)
part = stock - main - cross - ports - mount.pattern(layout) - counter.pattern(layout)
part = part.chamfer(1, Edges.between(stock.right, main.side))
model = part.chamfer(1, Edges.between(stock.left, main.side))
