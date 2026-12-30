from cbf import Box, Circle, Parameter, Sketch

place = Parameter(10)
plate = Box(80, 40, 10)
with Sketch(plate.top) as drill:
    Circle(d=8).at(x=place, y=place / 4)

model = plate - drill.extrude(-10)
