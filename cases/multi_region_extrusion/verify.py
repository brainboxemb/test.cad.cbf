"""Independent dimensions for a complete sketch with three circle regions.

---
rules: [SKETCH-01, EXTRUDE-01, JOIN, CUT-01, PARAMETER-01]
"""

from math import pi

from cases.spec import Case, Edit

SOURCE = "https://github.com/brainboxemb/lib.py.cad.cbpf/issues/440"


def geometry(kind, diameter=4, length=40):
    """Calculate material in the stock and the three half/full cylinders."""
    r = diameter / 2
    volume = 3 * pi * r * r * length
    if kind == "standalone":
        bounds = ((-20-r, -length/2, -8-r), (-20+r, length/2, 8+r))
        solids = 3
    elif kind == "join":
        volume = 72000 + volume / 2
        bounds = ((-20-r, -30, -15), (20, 30, 15))
        solids = 1
    else:
        volume = 72000 - volume / 2
        bounds = ((-20, -30, -15), (20, 30, 15))
        solids = 1

    def occupied(x, y, z):
        stock = -20 < x < 20 and abs(y) < 30 and abs(z) < 15
        rib = abs(y) < length/2 and any(
            (x+20)**2 + (z-center)**2 < r*r for center in (-8, 0, 8)
        )
        if kind == "standalone":
            return rib
        if kind == "join":
            return stock or rib
        return stock and not rib

    # Probe both sides of the stock wall, both rib ends and the empty gaps.
    points = set()
    for z in (-8, -4, 0, 4, 8):
        for x in (-20-r-0.25, -20-r+0.25, -20+r-0.25, -20+r+0.25):
            for y in (-length/2-0.25, -length/2+0.25, 0,
                      length/2-0.25, length/2+0.25):
                points.add((x, y, z))
    points.update(((0, 0, 0), (0, 31, 0), (-21, 0, 12)))
    probes = tuple((p, occupied(*p)) for p in sorted(points))
    return volume, bounds, probes, solids


def cases():
    """Each result is measured after independent edits and restoration."""
    for kind in ("standalone", "join", "cut"):
        volume, bounds, probes, solids = geometry(kind)
        edits = []
        for parameter, value, diameter, length in (
            ("diameter_mm", 6, 6, 40),
            ("length_mm", 48, 6, 48),
            ("diameter_mm", 4, 4, 48),
            ("length_mm", 40, 4, 40),
        ):
            v, b, p, count = geometry(kind, diameter, length)
            edits.append(Edit(parameter, f"{value} mm", v, b, p, solids=count))
        yield Case(
            "multi_region_extrusion/" + ("standalone" if kind == "standalone" else "symmetric-"+kind),
            "Extrude all three disconnected circles once: " + kind,
            volume, bounds, probes, origin=SOURCE, solids=solids, edits=tuple(edits),
        )
