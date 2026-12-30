from cbf import Box, Cylinder, Linear

plate = Box(100, 40, 10)
boss = Cylinder(d=6, h=10).move(x=-30, z=5)
model = plate + boss.pattern(Linear(4, x=20))
