"""The same hollow tool requested explicitly as a native feature pattern."""
from cbf import Box, Cylinder, Linear

plate = Box(80, 30, 6)
post = Cylinder(d=12, h=12).move(x=-30, z=9)
bore = Cylinder(d=5, h=16).move(x=-30, z=9)
tool = post - bore
joined = plate + tool
model = joined.pattern(tool, Linear(4, x=20))
