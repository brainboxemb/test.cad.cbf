"""Upstream SolidCraft regression: overlapping explicit."""
from math import cos,pi,sin
from cbf import Anchor, Box, Cylinder, Parameter

ring_radius_mm = Parameter(25)
plate = Box(100,100,5,anchor=Anchor.BOTTOM)
for i in range(5):
    for j in range(5):
        plate = plate-Cylinder(d=10,h=7).at(x=-30+15*i,y=-30+15*j,z=2.5)
for i in range(8):
    angle = i*pi/4
    plate = plate-Cylinder(d=10,h=7).at(
        x=ring_radius_mm*cos(angle),y=ring_radius_mm*sin(angle),z=2.5)
model = plate
