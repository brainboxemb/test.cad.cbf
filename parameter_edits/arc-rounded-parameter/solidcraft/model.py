from cbf import Outline, Parameter, Plane, Sketch

size = Parameter(40)
with Sketch(Plane.XY) as drawing:
    (
        Outline(0, 0)
        .line_to(size, 0)
        .arc_to(size, 20, through=(size + 4, 10), radius=3)
        .line_to(0, 20)
        .close()
    )

model = drawing.extrude(5)
