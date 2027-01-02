from cbf import Axis, Box, Rectangle, Circular, Plane, Sketch

plate = Box(60, 40, 20)
with Sketch(Plane.XY) as drill:
    Rectangle(6, 6).at(x=12)

opening = drill.extrude(through_all=True)
model = plate - opening.pattern(Circular(2, angle=90, axis=Axis.X, center=(0, 0, 0)))
