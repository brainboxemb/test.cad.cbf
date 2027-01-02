from cbf import Cylinder, Circular, Edges

disc = Cylinder(d=60, h=10)
hole = Cylinder(d=6, h=20).move(x=20)
holes = hole.pattern(Circular(8))
part = disc - holes
part = part.chamfer(1, Edges.between(disc.top, holes.side))
model = part.chamfer(1, Edges.between(disc.bottom, holes.side))
