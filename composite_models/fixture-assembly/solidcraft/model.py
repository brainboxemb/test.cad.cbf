"""Fixture with two drilled plates and four linked spacer components."""
from cbf import Box, Component, Cylinder, Rectangular, component

@component
class Spacer:
    def build(self):
        return Cylinder(d=12, h=20) - Cylinder(d=5, h=30)

def drilled_plate():
    stock = Box(80, 60, 6)
    hole = Cylinder(d=5, h=20).move(x=-30, y=-20)
    return stock - hole.pattern(Rectangular(2, 2, x=60, y=40))

with Component("Fixture") as model:
    with Component("Lower plate"):
        drilled_plate().move(z=-13)
    with Component("Upper plate"):
        drilled_plate().move(z=13)
    with Component("Spacers"):
        for x in (-30, 30):
            for y in (-20, 20):
                Spacer().at(x=x, y=y)
