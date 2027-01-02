"""A hollow post as a separate tool: the fixed-count shorthand must work."""
from cbf import Box, Cylinder, Linear

plate = Box(80, 30, 6)
post = Cylinder(d=12, h=12).move(x=-30, z=9)
bore = Cylinder(d=5, h=16).move(x=-30, z=9)
tool = post - bore
model = plate + tool.pattern(Linear(4, x=20))
