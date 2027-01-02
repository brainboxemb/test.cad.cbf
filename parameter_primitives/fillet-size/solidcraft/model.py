from cbf import Axis, Box, Edges, Parameter

rounding = Parameter(3)
plate = Box(40, 30, 10)
model = plate.fillet(rounding, Edges.along(Axis.Z))
