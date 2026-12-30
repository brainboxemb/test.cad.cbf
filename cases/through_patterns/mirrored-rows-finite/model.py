from cbf import Box, Cylinder, Linear, Plane

plate = Box(80, 60, 10)
seed = Cylinder(d=6, h=20).move(x=-28, y=-14)
left = seed.pattern(Linear(3, x=12)).pattern(Linear(2, y=28))
model = plate - left - left.mirror(Plane.YZ)
