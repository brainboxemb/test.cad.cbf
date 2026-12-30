from cbf import Parameter, Plane, Rectangle, Sketch

size = Parameter(80)
with Sketch(Plane.XY) as drawing:
    Rectangle(size, size / 2, radius=size / 8)

model = drawing.extrude(10)
