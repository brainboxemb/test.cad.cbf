"""Distinguish equal-sized edges by checking material near each candidate."""

from math import pi

from cases.spec import Case

CENTERS = ((-12, -8), (12, -8), (-12, 8), (12, 8))


def rim_volume(radius, operation):
    """Material removed by a 1 mm rim on a through bore."""
    if operation == "chamfer":
        return pi * (radius + 1/3)
    return 2*pi*(radius*(1-pi/4) + 5/6-pi/4)


def cases():
    """Four interchangeable holes, each selected at either end and after rotation."""
    for radius in (3, 4):
        for selected in range(4):
            for face, sign in (("top", 1), ("bottom", -1)):
                for operation in ("chamfer", "fillet"):
                    for rotated in (False, True):
                        lines = ["from cbf import Box, Cylinder, Edges", "plate = Box(60, 40, 10)"]
                        for i, (x, y) in enumerate(CENTERS):
                            lines.append(f"h{i} = Cylinder(d={2*radius}, h=20).move(x={x}, y={y})")
                        lines.append("part = plate - h0 - h1 - h2 - h3")
                        if rotated:
                            lines.append("part = part.rotate(z=90)")
                        lines.append(f"model = part.{operation}(1, Edges.between(plate.{face}, h{selected}.side))")
                        probes = []
                        for i, (x, y) in enumerate(CENTERS):
                            for s in (-1, 1):
                                px, py = x+radius+0.15, y
                                if rotated:
                                    px, py = -py, px
                                probes.append(((px, py, s*4.9), not (i == selected and s == sign)))
                            px, py = (-y, x) if rotated else (x, y)
                            probes.append(((px, py, 0), False))
                        bounds = ((-20,-30,-5),(20,30,5)) if rotated else ((-30,-20,-5),(30,20,5))
                        yield Case(
                            f"edges/r{radius}-hole-{selected+1}-{face}-{operation}-z{90 if rotated else 0}",
                            "Only the named rim may change; all other rims remain sharp.",
                            "\n".join(lines)+"\n",
                            24000-4*pi*radius**2*10-rim_volume(radius, operation),
                            bounds, tuple(probes),
                            "CBF EDGE-04 extended with local material checks", solids=1,
                        )
