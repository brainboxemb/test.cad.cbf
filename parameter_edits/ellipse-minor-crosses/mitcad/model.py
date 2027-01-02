from cbf import Ellipse, Parameter, Plane, Sketch

b = Parameter(20)
with Sketch(Plane.XY) as drawing:
    Ellipse(40, b)

model = drawing.extrude(5)
