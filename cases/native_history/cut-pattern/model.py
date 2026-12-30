from cbf import Box, Cylinder, Linear

plate = Box(100, 40, 10)
hole = Cylinder(d=6, h=20).move(x=-30)
model = plate - hole.pattern(Linear(4, x=20))
