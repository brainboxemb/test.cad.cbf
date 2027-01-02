"""Repeated joined pins with root fillets, including changes to grid row count."""
from cbf import Box, Cylinder, Edges, Parameter, Rectangular, Type

rows = Parameter(3, Type.COUNT)
base = Box(80, 60, 6)
pin = Cylinder(d=6, h=20).move(x=-24, y=-21, z=11)
joined = base + pin
rounded = joined.fillet(1, Edges.between(base.top, pin.side))
model = rounded.pattern([pin, rounded], Rectangular(4, rows, x=16, y=14))
