"""Rail seam support with a beveled section and self-supporting hole roofs."""
from cbf import Outline, Parameter, Plane, Sketch

wall = Parameter(5)
with Sketch(Plane.XZ) as section:
    (
        Outline(-17, 0).line_to(wall - 1, 0).line_to(wall, 1)
        .line_to(wall, 32).line_to(wall - 1, 33).line_to(0, 33)
        .line_to(0, 6).line_to(-17, 6).line_to(-18, 5)
        .line_to(-18, 1).close()
    )

support = section.extrude(110, centered=True)

with Sketch(Plane.YZ) as holes:
    for station, radius in ((-47, 4.25), (47, 4.25), (-22, 3.3), (22, 3.3)):
        tangent = radius / 2**0.5
        (
            Outline(station - tangent, 19.5 + tangent)
            .arc_to(station + tangent, 19.5 + tangent,
                    through=(station, 19.5 - radius))
            .line_to(station, 19.5 + 2*tangent).close()
        )

model = support - holes.extrude(wall)
