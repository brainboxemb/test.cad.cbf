"""Blind holes whose drill points extend below the specified cylindrical depth."""
from cbf import Box, DrillPoint, Parameter, Type

depth = Parameter(5)
angle = Parameter(118, Type.ANGLE)
plate = Box(60, 40, 12)
model = plate.hole(plate.top, d=6, at=[(-15, 0), (15, 0)], depth=depth,
                   bottom=DrillPoint(angle))
