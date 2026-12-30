from cbf import Box, Edges

base = Box(20, 20, 10)
lip = Box(10, 10, 10).move(x=10, z=10)
model = (base + lip).chamfer(1, Edges.between(base.top, lip.left))
