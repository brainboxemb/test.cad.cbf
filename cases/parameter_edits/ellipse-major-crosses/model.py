from cbf import Ellipse, Parameter, Plane, Sketch

a = Parameter(40)
with Sketch(Plane.XY) as drawing:
    Ellipse(a, 20)

model = drawing.extrude(5)
