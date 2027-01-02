from cbf import Box, Circle, Linear, Parameter, Sketch

thickness = Parameter(10)
plate = Box(60, 40, thickness)
with Sketch(plate.top) as drill:
    Circle(d=6).at(x=-20)

opening = drill.extrude(through_all=True).pattern(Linear(3, x=20))
model = plate - opening
