from cbf import Box, Cylinder, Plane

plate = Box(100, 40, 10)
hole = Cylinder(d=6, h=20).move(x=20)
model = plate - (hole + hole.mirror(Plane.YZ))
