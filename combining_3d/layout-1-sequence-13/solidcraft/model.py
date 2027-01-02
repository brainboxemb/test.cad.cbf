from cbf import Box

a = Box(20, 16, 12).move(x=0, y=0, z=0)
b = Box(17, 15, 11).move(x=6.5, y=-4.5, z=2.5)
c = Box(17, 14, 11).move(x=-5.5, y=5, z=-3.5)
d = Box(12, 15, 20).move(x=0, y=3.5, z=0)
model = (a + b) - (c + d)
