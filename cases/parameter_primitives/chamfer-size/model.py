from cbf import Axis, Box, Edges, Parameter

bevel = Parameter(3)
plate = Box(40, 30, 10)
model = plate.chamfer(bevel, Edges.along(Axis.Z))
