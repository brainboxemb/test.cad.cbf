from cbf import Circle, Circular, Cylinder, Parameter, Sketch

a = Parameter(20)
disc = Cylinder(d=100, h=5)
with Sketch(disc.top) as drill:
    Circle(d=6).at(x=a).pattern(Circular(8))

model = disc - drill.extrude(-5)
