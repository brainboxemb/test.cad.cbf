from cbf import Parameter, Plane, Rectangle, Sketch

height = Parameter(8)
with Sketch(Plane.XY.offset(3)) as profile:
    Rectangle(30, 20)

model = profile.extrude(height)
