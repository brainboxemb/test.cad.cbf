"""Worktop, handed rail occurrences and two linked cross supports."""
from cbf import Axis, Box, Component, Cylinder, Linear, Outline, Plane, Rectangular, Sketch, component


@component
class Rail:
    def build(self):
        # The T-slot is off center. The side bores are not symmetric in Y.
        with Sketch(Plane.XZ) as section:
            (
                Outline(-10, 0).line_to(10, 0).line_to(10, 20)
                .line_to(5, 20).line_to(5, 17).line_to(8, 17)
                .line_to(8, 12).line_to(-4, 12).line_to(-4, 17)
                .line_to(-1, 17).line_to(-1, 20).line_to(-10, 20).close()
            )
        rail = section.extrude(100, centered=True)
        bolt = Cylinder(d=5, h=26, axis=Axis.X).move(y=-32, z=7)
        return rail - bolt.pattern(Linear(2, y=52))


@component
class CrossSupport:
    def build(self):
        beam = Box(70, 10, 6)
        screw = Cylinder(d=6, h=12).move(x=-25)
        return beam - screw.pattern(Linear(2, x=50))


with Component("MFT frame") as model:
    with Component("Rails"):
        first = Rail().at(x=-45)
        first.copy().rotate(z=180).at(x=45)
    with Component("Cross supports"):
        beam = CrossSupport().at(y=-40, z=13)
        beam.copy().at(y=40, z=13)
    with Component("Worktop"):
        top = Box(70, 100, 12).move(z=26)
        hole = Cylinder(d=8, h=20).move(x=-20, y=-36, z=26)
        top - hole.pattern(Rectangular(3, 4, x=20, y=24))
