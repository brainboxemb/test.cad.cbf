from cbf import Cylinder, Parameter

radius = Parameter(6)
place = Parameter(12)
model = Cylinder(r=radius, h=10).move(x=place)
