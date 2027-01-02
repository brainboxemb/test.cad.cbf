from cbf import Box, Circle, Linear, Plane, Sketch

plate = Box(80, 60, 10)
with Sketch(plate.top) as drill:
    Circle(d=6).at(x=-28, y=-14)

left = drill.extrude(through_all=True).pattern(Linear(3, x=12)).pattern(Linear(2, y=28))
right = left.mirror(Plane.YZ)
model = plate - left - right
