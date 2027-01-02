from cbf import Box, Cylinder, Linear, Plane, Edges

plate = Box(100, 60, 10)
seed = Cylinder(d=6, h=20).move(x=-30, y=12)
row = seed.pattern(Linear(2, x=20))
image = row.mirror(Plane.XZ)
part = plate - row - image
part = part.rotate(z=90)
model = part.chamfer(1, Edges.between(plate.bottom, image.side))
