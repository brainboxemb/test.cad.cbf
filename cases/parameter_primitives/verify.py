"""Check parameter links for independent shapes, cuts, finishing and placement.

---
rules: [PARAMETER-01, CONE-01, SPH-01, TORUS-01, EXTRUDE-01, HOLE-01,
        FILLET-01, CHAMFER-01, DRAFT-01, MIRROR-01, CIRCULAR-01]
"""
from math import cos, hypot, pi, radians, sin, tan

from cases.spec import Case, Edit

ISSUE = "https://github.com/brainboxemb/lib.py.cad.cbf/issues/83"


def sample(points, contains):
    """Calculate interior/exterior labels from the analytic solid."""
    return tuple((point, contains(*point)) for point in points)


def cone(top):
    """Frustum radius varies linearly over its height."""
    points = [(x,0,z) for x in (2,5,8,11,13) for z in (-8,0,8)]
    def radius(z):
        return 12+(top-12)*(z+10)/20
    probes = sample([p for p in points if abs(p[0]-radius(p[2]))>0.1],
                    lambda x,y,z: hypot(x,y)<radius(z))
    return pi*20*(144+12*top+top**2)/3, ((-12,-12,-10),(12,12,10)), probes


def sphere(radius):
    """Changing radius must not change the center of the sphere."""
    points = [(12+x,y,z) for x,y,z in ((0,0,0),(6,0,0),(11,0,0),
               (15,0,0),(0,6,6),(0,0,13),(-5,5,5))]
    probes = sample([p for p in points if abs(hypot(p[0]-12,p[1],p[2])-radius)>0.1],
                    lambda x,y,z: hypot(x-12,y,z)<radius)
    return (4*pi*radius**3/3, ((12-radius,-radius,-radius),(12+radius,radius,radius)), probes)


def torus(radius):
    """The center remains a hole while the radial and vertical thickness changes."""
    points = [(x,0,z) for x in (0,12,15,17,20,23,25,28) for z in (0,2,5)]
    def distance(x,y,z):
        return hypot(hypot(x,y)-20,z)
    probes = sample([p for p in points if abs(distance(*p)-radius)>0.1],
                    lambda x,y,z: distance(x,y,z)<radius)
    return 40*pi**2*radius**2, ((-20-radius,-20-radius,-radius),(20+radius,20+radius,radius)), probes


def extrusion(height):
    """The lower plane stays at z=3 while the top follows the extrusion length."""
    points = [(0,0,z) for z in (1,4,6,9,13,16,20)] + [(16,0,4)]
    probes = sample([p for p in points if abs(p[2]-3-height)>0.1],
                    lambda x,y,z: abs(x)<15 and abs(y)<10 and 3<z<3+height)
    return 600*height, ((-15,-10,3),(15,10,3+height)), probes


def blind(diameter, depth):
    """The blind bore has a flat floor and an unchanged opposite face."""
    radius = diameter/2
    points = [(10+x,0,z) for x in (0,2,3.5,5.5,7) for z in (-5,-1,1,3,5)]
    probes = sample([p for p in points if abs(p[2]-(6-depth))>0.1 and
                     abs(abs(p[0]-10)-radius)>0.1],
                    lambda x,y,z: not (hypot(x-10,y)<radius and z>6-depth))
    return 18000-pi*radius**2*depth, ((-25,-15,-6),(25,15,6)), probes


def finish(size, chamfer):
    """Only the four vertical corners change, with known cross-sectional area."""
    probes = []
    for sx in (-1,1):
        for sy in (-1,1):
            for dx,dy in ((0.2,0.2),(1.2,1.4),(2.3,2.1),(3.8,3.4),(6.1,5.2)):
                if chamfer:
                    distance = dx+dy-size
                    inside = distance>0
                else:
                    distance = size-hypot(max(size-dx,0),max(size-dy,0))
                    inside = distance>0
                if abs(distance)>0.05:
                    probes.append(((sx*(20-dx),sy*(15-dy),0),inside))
    probes += [((0,0,0),True),((21,0,0),False)]
    removed = (2 if chamfer else 4-pi)*size**2*10
    return 12000-removed, ((-20,-15,-5),(20,15,5)), tuple(probes)


def draft(angle):
    """Four walls lean toward the center; the bottom remains unchanged."""
    slope = tan(radians(angle))
    points = [(x,y,z) for x,y in ((0,0),(29,0),(27,0),(24,0),(0,19),(0,16))
              for z in (-9,0,9)]
    probes = sample([p for p in points if
                     abs(abs(p[0])-(30-(p[2]+10)*slope))>0.05 and
                     abs(abs(p[1])-(20-(p[2]+10)*slope))>0.05],
                    lambda x,y,z: abs(x)<30-(z+10)*slope and abs(y)<20-(z+10)*slope)
    return 48000-40000*slope+4/3*20**3*slope**2, ((-30,-20,-10),(30,20,10)), probes


def circle_position(place):
    """A fixed-size cut follows two coordinates; the volume never changes."""
    points = [(x,x/4,0) for x in (-20,-10,0,10,20,30)] + [(0,15,0),(0,-15,0)]
    probes = sample(points, lambda x,y,z: hypot(x-place,y-place/4)>4)
    return 32000-160*pi, ((-40,-20,-5),(40,20,5)), probes


def mirror(offset):
    """A reflection about x=offset moves the image center to 2*offset-5."""
    center = 2*offset-5
    probes = sample([(x,0,0) for x in (-15,-7,0,8,15,23,25,27,40,47,50)],
                    lambda x,y,z: abs(x-center)<5)
    # Do not classify points on a moved face.
    probes = tuple((p,inside) for p,inside in probes if abs(abs(p[0]-center)-5)>0.05)
    return 480, ((center-5,-4,-3),(center+5,4,3)), probes


def circular(sweep):
    """Three separate bores have a constant volume but move around their center."""
    centers = [(25*cos(radians(i*sweep/2)),25*sin(radians(i*sweep/2))) for i in range(3)]
    locations = [(25*cos(radians(a)),25*sin(radians(a)),0)
                 for a in range(0,181,15)] + [(0,0,0)]
    def distance(x,y,z):
        return min(hypot(x-cx,y-cy) for cx,cy in centers)
    probes = sample([p for p in locations if abs(distance(*p)-3)>0.1],
                    lambda x,y,z: distance(x,y,z)>3)
    return 100000-270*pi, ((-50,-50,-5),(50,50,5)), probes


def tapered(width):
    """Linear x and y tapers give a quadratic cross-sectional area."""
    points = [(x,y,z) for x,y in ((0,0),(20,0),(0,17),(14,0),(0,12),(0,8))
              for z in (-8,0,8)]
    def sizes(z):
        t = (z+10)/20
        return 25-10*t, 20+(width/2-20)*t
    probes = sample([p for p in points if abs(abs(p[0])-sizes(p[2])[0])>0.05 and
                     abs(abs(p[1])-sizes(p[2])[1])>0.05],
                    lambda x,y,z: abs(x)<sizes(z)[0] and abs(y)<sizes(z)[1])
    # Integrate (50-20*t)*(40+(width-40)*t) over the height.
    volume = 20*(2000+(50*(width-40)-800)/2-20*(width-40)/3)
    return volume, ((-25,-20,-10),(25,20,10)), probes


def sequence(id, description, initial, changes):
    """Create one scenario with several edits in the same native design."""
    return Case("parameter_primitives/"+id,description,*initial,origin=ISSUE,solids=1,
                edits=tuple(Edit(name,value,*expected) for name,value,expected in changes))


def cases():
    """Each operation changes to smaller/larger values and returns to the start."""
    for id,name,oracle,start,values in (
        ("cone-top-radius","top_radius",cone,4,(7,2,4)),
        ("sphere-radius","radius",sphere,10,(14,7,10)),
        ("torus-minor-radius","radius",torus,4,(6,3,4)),
        ("extrude-height","height",extrusion,8,(15,4,8)),
        ("fillet-size","rounding",lambda r: finish(r,False),3,(6,1,3)),
        ("chamfer-size","bevel",lambda r: finish(r,True),3,(6,1,3)),
        ("sketch-circle-position","place",circle_position,10,(30,-20,10)),
        ("mirror-plane-offset","offset",mirror,15,(25,0,15)),
        ("tapered-box-top","top_width",tapered,20,(32,12,20)),
    ):
        yield sequence(id,f"{name} must update geometry and return to its initial value.",
                       oracle(start),[(name,f"{value} mm",oracle(value)) for value in values])
    yield sequence("blind-hole-size","Diameter and depth change independently in a blind hole.",
                   blind(6,4),[("diameter","10 mm",blind(10,4)),("depth","8 mm",blind(10,8)),
                               ("diameter","6 mm",blind(6,8)),("depth","4 mm",blind(6,4))])
    yield sequence("draft-angle","Change the draft without moving the fixed bottom.",
                   draft(5),[("tilt",f"{angle} deg",draft(angle)) for angle in (12,2,5)])
    yield sequence("circular-solid-sweep","The three bores follow the sweep angle rather than merely retaining volume.",
                   circular(120),[("sweep",f"{angle} deg",circular(angle)) for angle in (180,60,120)])
