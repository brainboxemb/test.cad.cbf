"""Reproduce the hole-floor and invariant-anchor issues with analytic geometry.

---
rules: [HOLE-01, ANCHOR-01, PARAMETER-01, CONFIGURATION-01]
"""
from math import hypot, pi

from cases.spec import Case, Edit

ISSUES = "https://github.com/brainboxemb/lib.py.cad.cbf/issues/"


def pocket_hole():
    """Subtract a 2 mm pocket and a 3 mm bore through the remaining 4 mm."""
    probes = []
    for z in (-5, -3, -1):
        for x, y in ((0, 0), (1.4, 0), (1.6, 0), (0, 1.4), (0, 1.6),
                     (4, 5), (4, 7), (0, 10), (7, -5), (7, -7)):
            inside = not (z > -2 and abs(y) < 6) and hypot(x, y) > 1.5
            probes.append(((x, y, z), inside))
    return (16 * 30 * 6 - 16 * 12 * 2 - pi * 1.5**2 * 4,
            ((-8, -15, -6), (8, 15, 0)), tuple(probes))


def room(guide):
    """The front stays at y=2.3, and the back follows guide+1."""
    rear = guide + 1
    probes = []
    for x, z in ((0, 2.5), (4, 1), (-4, 4), (6, 2.5), (0, -0.5)):
        for y in (2, 2.4, 4.9, 5.1, 6.9, 7.1):
            inside = abs(x) < 5 and 0 < z < 5 and 2.3 < y < rear
            probes.append(((x, y, z), inside))
    return 50 * (rear - 2.3), ((-5, 2.3, 0), (5, rear, 5)), tuple(probes)


def cases():
    """Check both construction routes and each return to the initial size."""
    for name in ("pocket-floor-hole", "pocket-floor-control"):
        yield Case("upstream_regressions/" + name,
                   "A through bore at the pocket center must leave the same material.",
                   *pocket_hole(), origin=ISSUES + "90", solids=1)
    yield Case("upstream_regressions/configuration-anchor",
               "Switch Small and Medium without moving the anchored front.",
               *room(6), origin=ISSUES + "97", solids=1,
               edits=tuple(Edit("configuration", name, *room(guide),
                                operation="configuration")
                           for name, guide in (("Small", 4), ("Medium", 6),
                                               ("Small", 4), ("Medium", 6))))
    yield Case("upstream_regressions/parameter-anchor-control",
               "Change the same anchored box using ordinary native parameter edits.",
               *room(6), origin=ISSUES + "97", solids=1,
               edits=tuple(Edit("guide", f"{guide} mm", *room(guide))
                           for guide in (4, 6, 4, 6)))
