from cbf import Box, Circle, Linear, Rectangular, Sketch

plate = Box(80, 60, 10)
with Sketch(plate.top) as drill:
    Circle(d=6).at(x=-25, y=-15)

opening = drill.extrude(through_all=True)
holes = opening.pattern(Rectangular(3, 3, x=15, y=15, skip=[(0, 0), (1, 1)]))
model = plate - holes
