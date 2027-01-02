"""The joined cylinder and its bore are separate steps of one pattern."""
from cbf import Box, Cylinder, Linear

plate = Box(80, 30, 6)
post = Cylinder(d=12, h=12).move(x=-30, z=9)
bore = Cylinder(d=5, h=12).move(x=-30, z=9)
joined = plate + post
drilled = joined - bore
model = drilled.pattern([post, bore], Linear(4, x=20))
