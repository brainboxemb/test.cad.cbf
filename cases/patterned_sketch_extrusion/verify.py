"""Independent checks for one patterned sketch applied to a stock.

---
rules: [SKETCH-01, SKETCH-05, EXTRUDE-01, JOIN, CUT-01, PARAMETER-01]
"""

from math import pi

from cases.spec import Case, Edit

SOURCE = "https://github.com/brainboxemb/lib.py.cad.cbpf/issues/1203"


def geometry(kind, diameter=4, length=40, pitch=8):
    """Measure the three half cylinders independently of the model."""
    radius = diameter / 2
    sign = 1 if kind == "join" else -1
    volume = 96000 + sign * 3 * pi * radius**2 * length / 2
    bounds = ((-20-radius if kind == "join" else -20, -30, -20), (20, 30, 20))

    def occupied(x, y, z):
        stock = -20 < x < 20 and abs(y) < 30 and abs(z) < 20
        rib = abs(y) < length/2 and any(
            (x+20)**2 + (z-center)**2 < radius**2
            for center in (-pitch, 0, pitch)
        )
        return stock or rib if kind == "join" else stock and not rib

    probes = []
    for z in (-pitch, -pitch/2, 0, pitch/2, pitch):
        for x in (-20-radius-0.25, -20-radius+0.25,
                  -20+radius-0.25, -20+radius+0.25):
            for y in (-length/2-0.25, -length/2+0.25, 0,
                      length/2-0.25, length/2+0.25):
                p = (x, y, z)
                probes.append((p, occupied(*p)))
    return volume, bounds, tuple(probes)


def cases():
    """Check both operations and independent saved parameter changes."""
    for kind in ("join", "cut"):
        volume, bounds, probes = geometry(kind)
        edits = []
        for parameter, value, diameter, length, pitch in (
            ("diameter_mm", 6, 6, 40, 8),
            ("length_mm", 48, 6, 48, 8),
            ("pitch_mm", 10, 6, 48, 10),
            ("pitch_mm", 8, 6, 48, 8),
            ("length_mm", 40, 6, 40, 8),
            ("diameter_mm", 4, 4, 40, 8),
        ):
            v, b, p = geometry(kind, diameter, length, pitch)
            edits.append(Edit(parameter, f"{value} mm", v, b, p, solids=1))
        yield Case(
            "patterned_sketch_extrusion/symmetric-" + kind,
            "Apply three linked sketch circles in one symmetric " + kind,
            volume, bounds, probes, origin=SOURCE, solids=1, edits=tuple(edits),
        )
