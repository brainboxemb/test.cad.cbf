"""Open-frame corner bracket with two perpendicular fixing walls."""
from cbf import Axis, Box, Cylinder, Edges, Linear, Outline, Plane, Sketch

with Sketch(Plane.XY) as profile:
    Outline(0, 0).right(80).up(20).left(40).up(60).left(40).close()

frame = profile.extrude(24)
foot_x = Box(80, 12, 6).move(x=40, y=-6, z=3)
foot_y = Box(12, 80, 6).move(x=-6, y=40, z=3)
windows = Box(24, 20, 30).move(x=20, y=34, z=12).pattern(Linear(2, y=26))
side_hole = Cylinder(d=8, h=12, axis=Axis.X).move(x=4, y=34, z=14)
front_hole = Cylinder(d=8, h=24, axis=Axis.Y).move(x=55, y=10, z=14)
part = frame + foot_x + foot_y - windows
part = part - side_hole.pattern(Linear(2, y=26)) - front_hole.pattern(Linear(2, x=15))
model = part.chamfer(1, Edges.between(frame.top, windows.side))
