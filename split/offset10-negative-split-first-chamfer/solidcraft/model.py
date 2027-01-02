from cbf import Box, Cylinder, Linear, Plane, Edges

plate = Box(60, 40, 10)
slot = Box(80, 6, 20)
seed = Cylinder(d=4, h=20).move(x=-20, y=-12)
holes = seed.pattern(Linear(2, y=24))
plane = Plane.YZ.offset(-10)
part = (plate - slot).split(plane).negative - holes
model = part.chamfer(1, Edges.between(plate.top, holes.side))
