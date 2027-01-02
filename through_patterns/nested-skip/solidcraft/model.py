from cbf import Box, Circle, Linear, Rectangular, Sketch

plate = Box(80, 60, 10)
with Sketch(plate.top) as drill:
    Circle(d=6).at(x=-25, y=-15)

opening = drill.extrude(through_all=True)
holes = opening.pattern(Linear(3, x=15, skip=[1])).pattern(Linear(3, y=15, skip=[1]))
model = plate - holes
