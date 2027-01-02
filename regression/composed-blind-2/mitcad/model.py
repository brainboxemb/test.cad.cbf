from cbf import Box, Cylinder, Cone, Linear

plate = Box(80, 40, 10)
straight = Cylinder(d=3, h=2.5).move(x=-24, z=4.75)
tip = Cone(d=2, top_d=3, h=0.5).move(x=-24, z=3.25)
tool = straight + tip
model = plate - tool.pattern(Linear(2, x=16))
