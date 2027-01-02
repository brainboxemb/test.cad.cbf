from cbf import Box

a = Box(40, 20, 10).move(x=0)
b = Box(10, 20, 10).move(x=0)
c = Box(36, 20, 10).move(x=0)
d = Box(4, 20, 10).move(x=-12)
model = (a + b) - (c + d)
