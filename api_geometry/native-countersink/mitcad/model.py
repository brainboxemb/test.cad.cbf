"""Two native countersunk holes with editable head diameter and angle."""
from cbf import Box, Countersink, Parameter, Type

head_d = Parameter(10)
angle = Parameter(90, Type.ANGLE)
plate = Box(60, 40, 12)
model = plate.hole(plate.top, d=5, at=[(-15, 0), (15, 0)],
                   head=Countersink(head_d, angle=angle))
