"""Check parameter changes in the open native design, including a return to the start.

---
rules: [PARAMETER-01, RECT-02, PATTERN-03]
"""
from math import cos, sin, pi, hypot, radians

from cases.spec import Case, Edit

ISSUES = "https://github.com/brainboxemb/lib.py.cad.cbf/issues/"


def rounded(length, width, radius, angle=0):
    """Calculate area, rotated extents and local material at unambiguous points."""
    c, s = cos(radians(angle)), sin(radians(angle))
    x = (length/2-radius)*abs(c) + (width/2-radius)*abs(s) + radius
    y = (length/2-radius)*abs(s) + (width/2-radius)*abs(c) + radius
    probes = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            for dx, dy in ((0.7, 0.8), (3.4, 3.1), (6.2, 6.7), (9.1, 8.3)):
                px, py = sx*(length/2-dx), sy*(width/2-dy)
                distance = hypot(max(abs(px)-length/2+radius, 0),
                                 max(abs(py)-width/2+radius, 0))
                if abs(distance-radius) > 0.05:
                    probes.append(((c*px-s*py, s*px+c*py, 5), distance < radius))
    probes += [((0,0,5),True), ((x+1,0,5),False)]
    return ((length*width-(4-pi)*radius**2)*10,
            ((-x,-y,0),(x,y,10)), tuple(probes))


def ellipse(length, width):
    """Check both axes and the quadrants after the major axis changes."""
    probes = []
    for x in (-19,-9,-4,0,4,9,19):
        for y in (-19,-9,-4,0,4,9,19):
            v = (2*x/length)**2 + (2*y/width)**2
            if abs(v-1) > 0.04:
                probes.append(((x,y,2.5),v<1))
    return (pi*length*width*5/4, ((-length/2,-width/2,0),(length/2,width/2,5)),
            tuple(probes))


def circular(radius, count, hole_radius):
    """The volume stays constant; test the actual new and old hole positions."""
    probes = {}
    for distance in (12,20,27,35):
        for i in range(count):
            theta = 2*pi*i/count
            x,y = distance*cos(theta),distance*sin(theta)
            nearest = min(hypot(x-radius*cos(2*pi*j/count),
                                y-radius*sin(2*pi*j/count)) for j in range(count))
            if abs(nearest-hole_radius) > 0.05:
                probes[(x,y,0)] = nearest > hole_radius
    probes[(0,0,0)] = True
    return (pi*(50**2-count*hole_radius**2)*5,
            ((-50,-50,-2.5),(50,50,2.5)), tuple(probes.items()))


def count_geometry(count):
    """A count edit adds and removes actual holes, not just a parameter value."""
    probes = tuple(((-40+15*i,0,0), i>=count) for i in range(6))
    return (20000-count*pi*9*10, ((-50,-10,-5),(50,10,5)), probes)


def cylinder(radius, center):
    """Check radius and placement independently at each edit."""
    points = tuple(((x,0,0),abs(x-center)<radius) for x in (-3,1,7,11,15,19,23,29)
                   if abs(abs(x-center)-radius)>0.05)
    return (pi*radius**2*10, ((center-radius,-radius,-5),(center+radius,radius,5)), points)


def case(id, description, initial, changes, issue):
    """Create a case with independent geometry for every native edit."""
    return Case("parameter_edits/"+id, description, *initial,
                origin=ISSUES+str(issue), solids=1,
                edits=tuple(Edit(name,value,*expected) for name,value,expected in changes))


def cases():
    """Reproduce upstream examples and add controls that change more than volume."""
    for id,angle in (("rectangle-radius",0),("rectangle-radius-rotated",30),
                     ("outline-radius",0)):
        yield case(id, "Change only the corner radius; the stock dimensions must stay fixed.",
                   rounded(80,40,10,angle),
                   [("r",f"{r} mm",rounded(80,40,r,angle)) for r in (5,15,10,19,1,10)],57)
    yield case("rectangle-linked-size", "All dimensions follow one size; return to the initial shape.",
               rounded(80,40,10), [("size",f"{s} mm",rounded(s,s/2,s/8)) for s in (60,160,40,80)],57)
    yield case("ellipse-major-crosses", "The horizontal axis crosses the vertical axis and back.",
               ellipse(40,20), [("a",f"{a} mm",ellipse(a,20)) for a in (30,10,20,40)],81)
    yield case("ellipse-minor-crosses", "The vertical axis grows past the horizontal axis and back.",
               ellipse(40,20), [("b",f"{b} mm",ellipse(40,b)) for b in (30,60,40,20)],81)
    for count,hole_radius,label in ((6,4,"six"),(8,3,"eight")):
        yield case("circular-sketch-"+label, "All hole centers must follow the edited pattern radius.",
                   circular(20,count,hole_radius),
                   [("a",f"{a} mm",circular(a,count,hole_radius)) for a in (35,12,27,20)],80)
    yield case("solid-pattern-count", "Changing a solid cut pattern count must add or remove holes.",
               count_geometry(3), [("count",str(n),count_geometry(n)) for n in (2,6,3)],60)
    yield case("cylinder-radius-position", "Radius and center of a primitive must retain their links.",
               cylinder(6,12), [("radius","9 mm",cylinder(9,12)),
                               ("place","20 mm",cylinder(9,20)),
                               ("radius","6 mm",cylinder(6,20)),
                               ("place","12 mm",cylinder(6,12))],83)
