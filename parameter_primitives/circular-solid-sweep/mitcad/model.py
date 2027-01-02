from cbf import Box, Circular, Cylinder, Parameter, Type

sweep = Parameter(120, Type.ANGLE)
plate = Box(100, 100, 10)
seed = Cylinder(d=6, h=20).move(x=25)
model = plate - seed.pattern(Circular(3, angle=sweep))
