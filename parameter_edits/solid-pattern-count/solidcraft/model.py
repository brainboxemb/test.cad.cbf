from cbf import Box, Cylinder, Linear, Parameter, Type

count = Parameter(3, Type.COUNT)
holes = Cylinder(d=6, h=20).at(x=-40).pattern(Linear(count, x=15))

model = Box(100, 20, 10) - holes
