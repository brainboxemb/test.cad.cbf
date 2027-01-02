from cbf import Box, Parameter, Plane

offset = Parameter(15)
seed = Box(10, 8, 6).move(x=5)
model = seed.mirror(Plane.YZ.offset(offset))
