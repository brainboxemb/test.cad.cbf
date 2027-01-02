from cbf import Plane, Rectangle, Sketch

with Sketch(Plane.XY) as drawing:
    Rectangle(80, 40, radius=10)

model = drawing.extrude(10)
