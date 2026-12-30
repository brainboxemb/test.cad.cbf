from cbf import Configuration, Configurations, Edges, Outline, Parameter, Plane, Sketch, cadmath

size = Parameter(80)
wall = Parameter(4)
x, z, half = 12.88 + wall, 10.24 + wall, size / 2
with Sketch(Plane.XZ) as drawing:
    (
        Outline(0, 0)
        .line_to(0, half)
        .line_to(x, half, name="end")
        .line_to(x, z, name="side")
        .line_to(half, z, name="top")
        .line_to(half, 0, name="tip")
        .close()
    )

part = drawing.extrude(9)
part = part.fillet(6, Edges.between(part.face("end"), part.face("side")))
part = part.fillet(6, Edges.between(part.face("top"), part.face("tip")))
part = part.fillet(cadmath.min(10, half-x-6.25), Edges.between(part.face("side"), part.face("top")))
model = Configurations(
    part,
    Configuration("Medium"),
    Configuration("Small", size=60, wall=2),
)
