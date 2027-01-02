from cbf import Box

a = Box(40, 20, 10).move(x=0)
b = Box(20, 20, 10).move(x=15)
c = Box(25, 20, 10).move(x=-2.5)
d = Box(5, 20, 10).move(x=14.5)
model = (a - b) + (c - d)
