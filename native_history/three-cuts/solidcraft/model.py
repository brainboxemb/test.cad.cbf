from cbf import Box, Cylinder

plate = Box(100, 40, 10)
left = Cylinder(d=6, h=20).move(x=-30)
middle = Cylinder(d=6, h=20)
right = Cylinder(d=6, h=20).move(x=30)
model = plate - left - middle - right
