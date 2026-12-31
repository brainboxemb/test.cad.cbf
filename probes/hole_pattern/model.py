"""User API example from CBF issue 96."""
from cbf import Box, Linear

plate = Box(100, 40, 10)
drilled = plate.hole(plate.top, d=5, at=(-40, 0))
model = drilled.pattern(drilled, Linear(5, x=20))
