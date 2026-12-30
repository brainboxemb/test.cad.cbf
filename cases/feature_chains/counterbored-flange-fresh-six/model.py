"""Six separately placed bolt cuts, counterbores and chamfers."""
from math import cos, pi, sin

from cbf import Cylinder, Edges

deck = Cylinder(d=100, h=16)
hub = Cylinder(d=44, h=12).move(z=14)
model = deck + hub - Cylinder(d=24, h=40).move(z=6)

for index in range(6):
    angle = index * pi / 3
    x, y = 35 * cos(angle), 35 * sin(angle)
    bolt = Cylinder(d=6, h=30).move(x=x, y=y)
    counter = Cylinder(d=12, h=10).move(x=x, y=y, z=8)
    model = model - bolt - counter
    model = model.chamfer(1, Edges.between(deck.top, counter.side))
