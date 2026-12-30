from cbf import Box, Parameter

diameter = Parameter(6)
depth = Parameter(4)
plate = Box(50, 30, 12)
model = plate.hole(plate.top, d=diameter, at=(10, 0), depth=depth)
