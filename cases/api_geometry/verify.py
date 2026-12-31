"""Independent geometry for native hole forms, scale order and print compensation.

---
rules: [HOLE-01, HOLE-02, HOLE-03, SCALE-01, SCALE-02, SCALE-03,
        COMPENSATION-01, COMPENSATION-02, COMPENSATION-04, PARAMETER-01]
"""
from math import hypot, pi, radians, tan

from cases.spec import Case, Edit

SOURCE = "https://github.com/brainboxemb/lib.py.cad.cbf/blob/912e46662046f0413c5a951251a4fc89e9fc38a9/api/"


def hole_probes(radius_at, transitions):
    """Sample radial material at both hole locations and through the depth."""
    points = []
    for depth in (0.2, 0.8, 1.8, 2.8, 3.8, 4.7, 5.2, 6.1, 7.3, 9.1, 11.5):
        if any(abs(depth - step) < 0.05 for step in transitions):
            continue
        radius = radius_at(depth)
        for cx in (-15, 15):
            for r in (0, 1.2, 2.4, 2.8, 3.2, 4.2, 4.8, 5.4, 6.2):
                if radius is not None and abs(r - radius) < 0.05:
                    continue
                present = radius is None or r > radius
                points.append(((cx + r, 0, 6 - depth), present))
                if r:
                    points.append(((cx, r, 6 - depth), present))
    points.extend((((0, 0, 0), True), ((31, 0, 0), False), ((0, 21, 0), False)))
    return tuple(points)


def countersink(head_d, angle):
    """Integrate a conical frustum above the circular through bore."""
    r, R = 2.5, head_d / 2
    h = (R - r) / tan(radians(angle / 2))
    removal = pi * (r*r*(12-h) + h*(R*R+R*r+r*r)/3)
    def radius_at(depth):
        return max(r, R - depth * tan(radians(angle / 2)))
    return (28800 - 2*removal, ((-30, -20, -6), (30, 20, 6)),
            hole_probes(radius_at, (h,)))


def counterbore(bore_d, head_d, head_depth):
    """A wider cylinder replaces the initial part of each through bore."""
    r, R = bore_d / 2, head_d / 2
    removal = pi * (R*R*head_depth + r*r*(12-head_depth))
    def radius_at(depth):
        return R if depth < head_depth else r
    return (28800 - 2*removal, ((-30, -20, -6), (30, 20, 6)),
            hole_probes(radius_at, (head_depth,)))


def drill_point(depth, angle):
    """The specified cylindrical depth is followed by the conical drill point."""
    r = 3
    h = r / tan(radians(angle / 2))
    removal = pi * r*r*(depth + h/3)
    def radius_at(distance):
        if distance < depth:
            return r
        if distance < depth + h:
            return r * (1-(distance-depth)/h)
        return None
    return (28800 - 2*removal, ((-30, -20, -6), (30, 20, 6)),
            hole_probes(radius_at, (depth, depth+h)))


def scaled(hole_first):
    """The bottom anchor stays at (7,-3,2); only an existing hole scales."""
    center = 13 if hole_first else 11
    rx, ry = (2.25, 0.75) if hole_first else (1.5, 1.5)
    points = []
    for z in (1, 2.5, 10, 17.5, 19):
        for x in (-9, -7, 7, 9, 10.2, 11, 12, 13, 14, 15, 16, 21, 23):
            for y in (-7, -5.7, -4.6, -3.9, -3, -2.1, -1.4, -0.3, 1):
                inside_stock = -8 < x < 22 and -6 < y < 0 and 2 < z < 18
                ratio = ((x-center)/rx)**2 + ((y+3)/ry)**2
                if inside_stock and abs(ratio-1) < 0.04:
                    continue
                points.append(((x, y, z), inside_stock and ratio > 1))
    return (30*6*16 - pi*rx*ry*16, ((-8,-6,2),(22,0,18)), tuple(points))


def correction(size):
    """One side gets the fixed plus relative correction, bounded by min/max."""
    return min(0.3, max(0.15, 0.1 + size*0.005))


def compensated_ring(outer, inner, height):
    """Two-sided diameters and a one-sided height follow the nominal dimensions."""
    R = outer/2 - correction(outer)
    r = inner/2 + correction(inner)
    h = height - correction(height)
    points = []
    for z in (0.2, 5, 10.05, h-0.1, h+0.1):
        for radius in (0, 3.8, 4.2, 5, 5.5, 8, 9.5, 10.1, 15, 15.5, 20, 24.5, 25.1):
            if min(abs(radius-r), abs(radius-R), abs(z-h)) < 0.04:
                continue
            present = r < radius < R and 0 < z < h
            points.append(((radius,0,z),present))
            if radius:
                points.append(((-radius,0,z),present))
    return pi*(R*R-r*r)*h, ((-R,-R,0),(R,R,h)), tuple(points)


def sequence(name, description, initial, changes, api):
    """Use a fresh baseline and measure each change in the same open design."""
    return Case("api_geometry/"+name, description, *initial, origin=SOURCE+api,
                solids=1, edits=tuple(Edit(key,value,*target)
                                     for key,value,target in changes))


def cases():
    """Target specific previously unisolated API behavior, not more catalog sizes."""
    yield sequence("native-countersink", "Two countersinks follow head diameter and angle.",
                   countersink(10,90), [
                       ("head_d","12 mm",countersink(12,90)),
                       ("angle","120 deg",countersink(12,120)),
                       ("head_d","8 mm",countersink(8,120)),
                       ("angle","90 deg",countersink(8,90)),
                       ("head_d","10 mm",countersink(10,90)),
                   ], "solid/operations/countersink.yml")
    yield sequence("native-counterbore", "Counterbore depth and both diameters are independent.",
                   counterbore(5,10,2.5), [
                       ("head_d","12 mm",counterbore(5,12,2.5)),
                       ("head_depth","4 mm",counterbore(5,12,4)),
                       ("bore_d","6 mm",counterbore(6,12,4)),
                       ("bore_d","5 mm",counterbore(5,12,4)),
                       ("head_depth","2.5 mm",counterbore(5,12,2.5)),
                       ("head_d","10 mm",counterbore(5,10,2.5)),
                   ], "solid/operations/counterbore.yml")
    yield sequence("native-drill-point", "Blind hole depth excludes the drill point.",
                   drill_point(5,118), [
                       ("depth","7 mm",drill_point(7,118)),
                       ("angle","135 deg",drill_point(7,135)),
                       ("depth","3 mm",drill_point(3,135)),
                       ("angle","118 deg",drill_point(3,118)),
                       ("depth","5 mm",drill_point(5,118)),
                   ], "solid/operations/drill_point.yml")
    for name,hole_first in (("scale-before-hole",False),("scale-before-control",False),
                            ("scale-after-hole",True)):
        yield Case("api_geometry/"+name,
                   "Keep the moved bottom anchor and verify hole geometry after scaling.",
                   *scaled(hole_first),origin=SOURCE+"solid/operations/scale.yml",solids=1)
    yield sequence("printer-compensation", "Check lower/upper compensation bounds and one-sided height.",
                   compensated_ring(20,10,10), [
                       ("outer","50 mm",compensated_ring(50,10,10)),
                       ("inner","30 mm",compensated_ring(50,30,10)),
                       ("inner","8 mm",compensated_ring(50,8,10)),
                       ("height","12 mm",compensated_ring(50,8,12)),
                       ("height","6 mm",compensated_ring(50,8,6)),
                       ("outer","20 mm",compensated_ring(20,8,6)),
                       ("inner","10 mm",compensated_ring(20,10,6)),
                       ("height","10 mm",compensated_ring(20,10,10)),
                   ], "component/compensation.yml")
