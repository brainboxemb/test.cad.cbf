from cbf import Edges, Outline, Parameter, Plane, Sketch

size = Parameter(40)
with Sketch(Plane.XY) as drawing:
    (
        Outline(0, 0)
        .line_to(size, 0)
        .arc_to(size, 20, through=(size + 4, 10), name="arc")
        .line_to(0, 20, name="back")
        .close()
    )

part = drawing.extrude(5)
model = part.fillet(3, Edges.between(part.face("arc"), part.face("back")))
