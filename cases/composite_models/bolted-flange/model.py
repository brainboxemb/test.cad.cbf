"""Revolved hub flange with a bolt circle and finished bolt-hole entrances."""
from cbf import Axis, Circular, Cylinder, Edges, Outline, Plane, Sketch

with Sketch(Plane.XZ) as profile:
    (
        Outline(12, 0).right(38).up(10)
        .left(28, name="bolt_deck").up(16).left(10).close()
    )

flange = profile.revolve(Axis.Y)
hole = Cylinder(d=9, h=20).move(x=35, z=5)
bolts = hole.pattern(Circular(6))
model = (flange - bolts).chamfer(1, Edges.between(flange.face("bolt_deck"), bolts.side))
