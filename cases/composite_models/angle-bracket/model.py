"""Load-bearing angle with internal fillet and two orthogonal bolt rows."""
from cbf import Axis, Cylinder, Edges, Linear, Outline, Plane, Sketch

with Sketch(Plane.XZ) as profile:
    (
        Outline(0, 0).right(40).up(6)
        .left(34, name="floor").up(24, name="inside")
        .left(6).close()
    )

angle = profile.extrude(60, centered=True)
angle = angle.fillet(2, Edges.between(angle.face("floor"), angle.face("inside")))
foot_hole = Cylinder(d=8, h=20).move(x=25, y=-15, z=3)
wall_hole = Cylinder(d=6, h=20, axis=Axis.X).move(x=3, y=-15, z=20)
model = angle - foot_hole.pattern(Linear(2, y=30)) - wall_hole.pattern(Linear(2, y=30))
