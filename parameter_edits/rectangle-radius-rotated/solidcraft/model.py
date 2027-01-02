from cbf import Parameter, Plane, Rectangle, Sketch

r = Parameter(10)
with Sketch(Plane.XY) as drawing:
    Rectangle(80, 40, radius=r).rotate(30)

model = drawing.extrude(10)
