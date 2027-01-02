from cbf import Outline, Parameter, Plane, Sketch

r = Parameter(3)
with Sketch(Plane.XY) as drawing:
    Outline(0, 0).right(30).up(10).left(20, radius=r).up(20).left(10).close()

model = drawing.extrude(5)
