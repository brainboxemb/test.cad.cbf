from cbf import Box, Edges

plate = Box(60, 40, 10)
a = Box(20, 20, 4).move(x=20, z=4)
b = Box(20, 20, 4).move(x=28, y=15, z=4)
part = plate - a - b
model = part.chamfer(1, Edges.between(a.bottom, a.left))
