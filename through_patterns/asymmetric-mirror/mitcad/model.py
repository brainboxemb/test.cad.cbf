"""An asymmetric L-shaped through cut reflected in YZ."""
from cbf import Box, Outline, Plane, Sketch

plate = Box(80, 60, 10)
with Sketch(plate.top) as profile:
    Outline(-28, -20).right(14).up(5).left(8).up(9).left(6).close()

opening = profile.extrude(through_all=True)
model = plate - opening - opening.mirror(Plane.YZ)
