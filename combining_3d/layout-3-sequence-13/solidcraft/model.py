from cbf import Box

a = Box(24, 24, 16).move(x=-4, y=3, z=1)
b = Box(24, 22, 13).move(x=4, y=-5, z=4.5)
c = Box(21, 14, 14).move(x=-9.5, y=2, z=-4)
d = Box(18, 22, 9).move(x=4, y=-1, z=-3.5)
model = (a + b) - (c + d)
