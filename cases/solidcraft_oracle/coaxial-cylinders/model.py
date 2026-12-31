"""Upstream SolidCraft regression: coaxial cylinders."""
from cbf import Anchor, Cylinder, Parameter

offset_mm = Parameter(20)
a = Cylinder(d=20,h=30,anchor=Anchor.BOTTOM)
b = Cylinder(d=20,h=30,anchor=Anchor.BOTTOM).move(z=offset_mm)
model = a+b
