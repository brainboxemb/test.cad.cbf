from cbf import Box, Circle, Linear, Parameter, Sketch, Type

count = Parameter(3, Type.COUNT)
plate = Box(100, 20, 10)
with Sketch(plate.top) as drill:
    Circle(d=6).at(x=-40)

model = plate - drill.extrude(through_all=True).pattern(Linear(count, x=15))
