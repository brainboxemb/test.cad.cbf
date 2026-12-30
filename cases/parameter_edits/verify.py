"""Check parameter changes in the open native design, including a return to the start.

---
rules: [PARAMETER-01, RECT-02, PATTERN-03]
"""
from math import asin, cos, sin, pi, hypot, radians, sqrt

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


    for id in ("configuration-rounded-corner", "configuration-solid-fillet"):
        initial = coupler(80,4)
        yield Case("parameter_edits/"+id,
                   "Switch Medium and Small repeatedly in the same design; every corner must return.",
                   *initial, origin=ISSUES+"58", solids=1,
                   edits=tuple(Edit("configuration",name,*coupler(size,wall),
                                    operation="configuration")
                               for name,size,wall in (("Small",60,2),("Medium",80,4),
                                                      ("Small",60,2),("Medium",80,4))))
    for id in ("arc-rounded-parameter","arc-rounded-solid"):
        yield case(id, "Round a line-to-arc corner; compare sketch and solid fillet strategies.",
                   arc_corner(40), [("size",f"{s} mm",arc_corner(s)) for s in (25,55,40)],59)
    yield case("arc-rounded-literal", "Control: the same rounded arc with no parameter.",
               arc_corner(40), [],59)
    yield case("outline-concave-radius", "Vary an internal corner radius without moving the straight edges.",
               concave(3), [("r",f"{r} mm",concave(r)) for r in (1,7,3)],57)
    yield case("through-pattern-count", "Control: a native through-cut feature pattern should retain its count link.",
               count_geometry(3), [("count",str(n),count_geometry(n)) for n in (2,6,3)],60)


def coupler(size, wall):
    """L-shaped cross section with two convex and one concave quarter-circle fillets."""
    half = size/2
    x,z = 12.88+wall,10.24+wall
    radius = min(10,half-x-6.25)
    area = x*half+(half-x)*z+(1-pi/4)*(radius**2-2*6**2)
    probes = (
        ((2,-4.5,half-1),True), ((half-1,-4.5,2),True),
        ((x-0.1,-4.5,half-0.1),False), ((half-0.1,-4.5,z-0.1),False),
        ((x+0.2,-4.5,z+0.2),True), ((x+radius+0.2,-4.5,z+0.2),False),
        ((half-1,-4.5,half-1),False),
    )
    return area*9, ((0,-9,0),(half,0,half)), probes


def arc_integral(radius, y):
    """Integral of sqrt(radius²-y²), used for the circle and tangent fillet."""
    return (y*sqrt(max(0,radius**2-y**2))+radius**2*asin(y/radius))/2


def arc_corner(size):
    """Integrate the rounded profile independently of CBF and the CAD engines.

    The large arc has radius 14.5 and center (size-10.5, 10).
    The 3 mm fillet at the upper end is tangent to the arc and the y=20 line.
    Its center is at y=17 and radius 11.5 from the large arc's center.
    """
    big, small = 14.5, 3
    center = size-10.5
    fillet_center = center+sqrt((big-small)**2-7**2)
    tangent = 10+7*big/(big-small)
    area = (center*tangent+arc_integral(big,tangent-10)-arc_integral(big,-10)
            +fillet_center*(20-tangent)+arc_integral(small,3)
            -arc_integral(small,tangent-17))
    probes = [((2,2,2.5),True),((-1,10,2.5),False)]
    for y in (1,5,10,15,19.5,19.9):
        boundary = (center+sqrt(big**2-(y-10)**2) if y<tangent
                    else fillet_center+sqrt(small**2-(y-17)**2))
        probes += [((boundary-0.2,y,2.5),True),((boundary+0.2,y,2.5),False)]
    return area*5, ((0,0,0),(size+4,20,5)), tuple(probes)


def concave(radius):
    """The inside corner of the 500 mm² L-shaped profile gains material."""
    area = 500+(1-pi/4)*radius**2
    probes = [((5,25,2.5),True),((25,5,2.5),True),((25,25,2.5),False)]
    for offset in (0.2,0.7,1.5,2.5,4):
        distance = hypot(offset-radius,offset-radius)
        if abs(distance-radius)>0.05:
            # The fillet only adds material within the r by r corner square.
            probes.append(((10+offset,10+offset,2.5),offset<radius and distance>radius))
    return area*5, ((0,0,0),(30,30,5)), tuple(probes)
