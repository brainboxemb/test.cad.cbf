from cbf import Box, Circle, Linear, Sketch

plate = Box(100, 40, 10)
with Sketch(plate.top) as drill:
    Circle(d=6).at(x=-30)

model = plate - drill.extrude(through_all=True).pattern(Linear(4, x=20))
