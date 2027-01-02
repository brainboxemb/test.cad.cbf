from cbf import Configuration, Configurations, Outline, Parameter, Plane, Sketch, cadmath

size = Parameter(80)
wall = Parameter(4)
x, z, half = 12.88 + wall, 10.24 + wall, size / 2
with Sketch(Plane.XZ) as drawing:
    (
        Outline(0, 0)
        .line_to(0, half)
        .line_to(x, half, radius=6)
        .line_to(x, z, radius=cadmath.min(10, half - x - 6.25))
        .line_to(half, z, radius=6)
        .line_to(half, 0)
        .close()
    )

model = Configurations(
    drawing.extrude(9),
    Configuration("Medium"),
    Configuration("Small", size=60, wall=2),
)
