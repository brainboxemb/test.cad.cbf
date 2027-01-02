from cbf import Box, Cylinder, Edges, Outline, Plane, Sketch

with Sketch(Plane.XY) as profile:
    Outline(-20, -10).right(40, name="south").up(20, name="east").left(40, name="north").close(name="west")

plate = profile.extrude(10)
hole = Cylinder(d=6, h=14).move(z=5)
post = Box(6, 6, 4).move(x=12, z=10)
part = plate - hole + post
part = part.rotate(z=90)
model = part.chamfer(2, Edges.between(plate.face("north"), plate.face("east")))
