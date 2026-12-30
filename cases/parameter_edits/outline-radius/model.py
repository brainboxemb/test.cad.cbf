from cbf import Outline, Parameter, Plane, Sketch

r = Parameter(10)
with Sketch(Plane.XY) as drawing:
    (
        Outline(-40, -20)
        .line_to(40, -20, radius=r)
        .line_to(40, 20, radius=r)
        .line_to(-40, 20, radius=r)
        .close(radius=r)
    )

model = drawing.extrude(10)
