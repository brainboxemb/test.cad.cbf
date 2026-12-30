"""Check native through-cut patterns, especially their documented fallback paths.

---
rules: [THROUGH-01, THROUGH-02, PATTERN-03, PATTERN-05, EDGE-04, PARAMETER-01]
"""
from math import hypot, pi

from cases.spec import Case, Edit

SOURCE = "https://github.com/brainboxemb/lib.py.cad.cbf/blob/cb2b15fa9f773b11454d6a43e35eeae9f8c9cacc/docs/architecture/through.md"


def grid(positions, selected, chamfer=False):
    """Check all occupied and skipped holes, both rims and untouched stock."""
    probes = []
    for x, y in positions:
        for dx, z in ((0, 0), (3.4, 4.8), (3.4, -4.8), (4.2, 4.8)):
            point = (x + dx, y, z)
            radius = 3 + max(0, z - 4) if chamfer else 3
            empty = any(hypot(point[0]-cx, y-cy) < radius for cx, cy in selected)
            probes.append((point, not empty))
    probes += [((0, 25, 0), True), ((41, 0, 0), False)]
    cut = 90*pi + (pi*(3+1/3) if chamfer else 0)
    return 48000-len(selected)*cut, ((-40,-30,-5),(40,30,5)), tuple(probes)


def stacked(both):
    """A face-based cut travels into its material; a free plane cuts both sides."""
    probes = []
    for z in (-12,12):
        for x in (-20,0,20):
            probes += [((x,0,z), z == 12 and not both), ((x,4,z),True)]
    probes += [((0,0,0),False), ((0,20,-12),True), ((0,20,12),True)]
    return 57600-(2 if both else 1)*3*54*pi, ((-40,-30,-15),(40,30,15)), tuple(probes)


def cross(circle):
    """Two perpendicular cuts meet at x=12; count the shared material only once."""
    # The overlap of two equal perpendicular cylinders is 16*r^3/3.
    # The corresponding overlap of two square channels is a 6 mm cube.
    area, overlap = (9*pi,144) if circle else (36,216)
    points = [(12+x,y,z) for x in (0,2.1,3.8,5) for y,z in
              ((0,0),(0,8),(15,0),(15,8),(2.1,2.1),(2.1,4.2),(4.2,2.1))]
    def inside(x,y,z):
        dx = x-12
        if circle:
            return hypot(dx,y)>3 and hypot(dx,z)>3
        return not (abs(dx)<3 and (abs(y)<3 or abs(z)<3))
    probes = tuple((point,inside(*point)) for point in points)
    return 48000-60*area+overlap, ((-30,-20,-10),(30,20,10)), probes


def thickness(value, through):
    """The plate thickness changes; only a through-cut must follow it all the way."""
    depth = value if through else min(10,value)
    probes = []
    for x in (-20,0,20):
        for z in (-value/2+0.5, 0.1, value/2-0.5):
            probes += [((x,0,z), z<value/2-depth), ((x,4,z),True)]
    probes += [((0,15,0),True), ((31,0,0),False)]
    return 2400*value-27*pi*depth, ((-30,-20,-value/2),(30,20,value/2)), tuple(probes)


def cases():
    """Cover native repetition, expanded cuts, changed thickness and local edge identity."""
    full = [(x,y) for x in (-25,-10,5) for y in (-15,0,15)]
    for name, selected, chamfer in (
        ("grid",full,False),
        ("grid-skip",[p for p in full if p not in ((-25,-15),(-10,0))],False),
        ("nested",full,False),
        ("nested-skip",[p for p in full if p[0]!=-10 and p[1]!=0],False),
        ("nested-chamfer",full,True),
        ("nested-skip-chamfer",[p for p in full if p[0]!=-10 and p[1]!=0],True),
    ):
        description = "Every retained hole is cut; skipped positions remain solid."
        if chamfer:
            description += " Only the retained top rims receive a 1 mm chamfer."
        yield Case("through_patterns/"+name, description,
                   *grid(full,selected,chamfer), origin=SOURCE, solids=1)
    mirrored = [(x,y) for x in (-28,-16,-4,4,16,28) for y in (-14,14)]
    yield Case("through_patterns/mirrored-rows",
               "Two nested rows and their mirror must cut all twelve distinct locations.",
               *grid(mirrored,mirrored), origin=SOURCE, solids=1)
    for name,both in (("stack-lower-face",False),("stack-upper-face",True),("stack-plane",True)):
        yield Case("through_patterns/"+name,
                   "Three cuts reach the intended plate or both plates, without filling the gap.",
                   *stacked(both),origin=SOURCE)
    for name,circle in (("cross-circle",True),("cross-square",False)):
        yield Case("through_patterns/"+name,
                   "A copy turned off the sketch plane cuts the full 40 mm width, not the first 20 mm depth.",
                   *cross(circle),origin=SOURCE,solids=1)
    for name,through in (("thickness-through",True),("thickness-fixed",False)):
        yield Case("through_patterns/"+name,
                   "Change the plate thickness in CAD; compare a through cut with a fixed 10 mm cutter.",
                   *thickness(10,through),origin=SOURCE,solids=1,
                   edits=tuple(Edit("thickness",f"{v} mm",*thickness(v,through)) for v in (18,6,10)))

    for name,description,selected in (
        ("mirrored-rows-single", "Does a single through-cut row mirror correctly?",
         [p for p in mirrored if p[1]==-14]),
        ("mirrored-rows-plane", "Does a free two-sided sketch plane avoid the mirrored face direction problem?",mirrored),
        ("mirrored-rows-explicit", "Independent right-hand cuts, same hole locations, without a mirror.",mirrored),
        ("mirrored-rows-finite", "Repeat the same mirror and nested pattern using finite cutter bodies.",mirrored),
    ):
        yield Case("through_patterns/"+name, description,
                   *grid(mirrored,selected),origin=SOURCE,solids=1)


    for name in ("asymmetric-mirror", "asymmetric-explicit"):
        yield Case("through_patterns/"+name,
                   "The reflected L-shaped opening preserves its Y coordinates and handedness.",
                   *asymmetric(), origin=SOURCE, solids=1)


def asymmetric():
    """Two L-shaped openings occupy the same Y interval, not opposite sides."""
    points = []
    for x in (-31,-27,-25,-23,-21,-17,-15,-13,13,15,17,21,23,25,27,31):
        for y in (-21,-19,-16,-14,-9,-5,5,9,14,16,19,21):
            # Interior and exterior of each of the two rectangles of the L.
            if abs(x)==22 or y==-15:
                continue
            cut = (14<abs(x)<28 and -20<y<-15) or (22<abs(x)<28 and -15<y<-6)
            points.append(((x,y,0),not cut))
    return 48000-2*(14*5+6*9)*10, ((-40,-30,-5),(40,30,5)), tuple(points)
