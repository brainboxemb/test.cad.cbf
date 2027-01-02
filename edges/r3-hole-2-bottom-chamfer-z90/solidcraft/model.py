from cbf import Box, Cylinder, Edges

plate = Box(60, 40, 10)
h0 = Cylinder(d=6, h=20).move(x=-12, y=-8)
h1 = Cylinder(d=6, h=20).move(x=12, y=-8)
h2 = Cylinder(d=6, h=20).move(x=-12, y=8)
h3 = Cylinder(d=6, h=20).move(x=12, y=8)
part = plate - h0 - h1 - h2 - h3
part = part.rotate(z=90)
model = part.chamfer(1, Edges.between(plate.bottom, h1.side))
