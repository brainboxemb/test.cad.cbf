from cbf import Box, Cylinder, Edges, Linear

plate = Box(100, 40, 10)
hole = Cylinder(d=6, h=20).move(x=-30)
holes = hole.pattern(Linear(4, x=20))
model = (plate - holes).chamfer(1, Edges.between(plate.top, holes.side))
