"""The reflected L shape is drawn directly in world coordinates."""
from cbf import Box, Outline, Sketch

plate = Box(80, 60, 10)
with Sketch(plate.top) as profile:
    Outline(-28, -20).right(14).up(5).left(8).up(9).left(6).close()
    Outline(28, -20).left(14).up(5).right(8).up(9).right(6).close()

model = plate - profile.extrude(through_all=True)
