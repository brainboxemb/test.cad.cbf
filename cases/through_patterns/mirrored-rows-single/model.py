from cbf import Box, Circle, Linear, Plane, Sketch

plate = Box(80, 60, 10)
with Sketch(plate.top) as drill:
    Circle(d=6).at(x=-28, y=-14)

row = drill.extrude(through_all=True).pattern(Linear(3, x=12))
model = plate - row - row.mirror(Plane.YZ)
