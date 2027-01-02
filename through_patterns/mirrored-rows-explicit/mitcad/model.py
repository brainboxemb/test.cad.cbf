from cbf import Box, Circle, Linear, Sketch

plate = Box(80, 60, 10)
with Sketch(plate.top) as left_drill:
    Circle(d=6).at(x=-28, y=-14)
with Sketch(plate.top) as right_drill:
    Circle(d=6).at(x=4, y=-14)

left = left_drill.extrude(through_all=True).pattern(Linear(3, x=12)).pattern(Linear(2, y=28))
right = right_drill.extrude(through_all=True).pattern(Linear(3, x=12)).pattern(Linear(2, y=28))
model = plate - left - right
