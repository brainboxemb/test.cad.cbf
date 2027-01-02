from cbf import Box, Edges

plate = Box(60, 40, 10)
a = Box(20, 20, 4).move(x=20, z=4)
b = Box(20, 20, 4).move(x=34, y=15, z=4)
part = plate - b - a
model = part.chamfer(1, Edges.between(b.bottom, a.left))
