from cbf import Box, Circle, Linear, Plane, Sketch

lower = Box(80, 60, 6).move(z=-12)
upper = Box(80, 60, 6).move(z=12)
with Sketch(lower.top) as drill:
    Circle(d=6).at(x=-20)

opening = drill.extrude(through_all=True).pattern(Linear(3, x=20))
model = (lower + upper) - opening
