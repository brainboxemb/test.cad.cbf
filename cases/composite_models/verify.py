"""Verify catalog-inspired parts by independent cross-sections and material probes.

---
rules: [REVOLVE-01, LOFT-01, SHELL-01, EDGE-04, THROUGH-02, PATTERN-03, COMPONENT-02]
"""
from math import cos, hypot, pi, sin

from cases.spec import Case

CATALOG = "https://github.com/brainboxemb/catalog.cad.cbpf/tree/main/models/basic/"


def samples(points, contains):
    """Classify test points using the nominal geometry, not the CAD model."""
    return tuple((p, contains(*p)) for p in points)


def rounded(x, y, length, width, radius):
    """Return whether a point is strictly inside a rounded rectangle."""
    return (abs(x) < length/2 and abs(y) < width/2 and
            hypot(max(abs(x)-length/2+radius, 0),
                  max(abs(y)-width/2+radius, 0)) < radius)


def capsule(x, y, a, b, radius):
    """Point inside a capsule whose end centers lie at x=a and x=b."""
    return hypot(x-min(max(x,a),b), y) < radius


def flange():
    """The axial bore, bolt circle and hub must survive the final rim chamfer."""
    centers = [(35*cos(i*pi/3),35*sin(i*pi/3)) for i in range(6)]
    points = [(x+dx,y,z) for x,y in centers
              for dx,z in ((0,5),(5,9.8),(5,0.2),(6,9.8))]
    points += [(0,0,15),(13,0,24),(24,0,24),(40,0,3),(49,0,1),(51,0,1),
               (16,0,11),(0,0,5)]
    # Avoid duplicates when several points probe the same location.
    points = list(dict.fromkeys(points))
    def contains(x,y,z):
        radial = hypot(x,y)
        stock = 12 < radial < (50 if z<10 else 22) and 0<z<26
        radius = 4.5 + max(0,z-9)
        return stock and not (z<10 and any(hypot(x-cx,y-cy)<radius for cx,cy in centers))
    volume = pi*((50**2-12**2)*10+(22**2-12**2)*16-6*(4.5**2*10+4.5+1/3))
    return volume, ((-50,-50,0),(50,50,26)), samples(points,contains)


def vents():
    """Check all eighteen vents, widened upper edges, and outer rounded corners."""
    centers = [(x,y) for x in (-39,-23,-7,9,25,41) for y in (-21,1,23)]
    points = [(x+dx,y,z) for x,y in centers
              for dx,z in ((0,2),(3.5,3.8),(3.5,0.2),(4.5,3.8))]
    points += [(59,39,2),(55,35,2),(0,-36,2),(61,0,2)]
    def contains(x,y,z):
        bevel = max(0,z-3)
        return (rounded(x,y,120,80,8) and
                not any(abs(x-cx)<3+bevel and abs(y-cy)<7+bevel for cx,cy in centers))
    volume = (120*80-(4-pi)*64)*4-18*(6*14*4+20+4/3)
    return volume, ((-60,-40,0),(60,40,4)), samples(points,contains)


def link():
    """Check the raised collar, tower, slot, and uncut connecting material."""
    points = [(x,y,z) for x in (-8,-2,7,14,18,23,26,32,40)
              for y in (0,4,8) for z in (2,9,16)]
    # Some points lie on the radius of a capsule or cylinder. Omit boundary probes.
    def distance(x,y,a,b):
        return hypot(x-min(max(x,a),b),y)
    points = [p for p in points if all(abs(value)>0.05 for value in
              (distance(p[0],p[1],0,32)-10,distance(p[0],p[1],0,14)-5,
               distance(p[0],p[1],0,14)-3,hypot(p[0]-32,p[1])-10,
               hypot(p[0]-32,p[1])-7))]
    def contains(x,y,z):
        material = ((z<8 and capsule(x,y,0,32,10)) or
                    (8<z<11 and capsule(x,y,0,14,5)) or
                    (8<z<20 and hypot(x-32,y)<10))
        return material and not capsule(x,y,0,14,3) and hypot(x-32,y)>7
    volume = (32*20+100*pi)*8 + 100*pi*12 + (14*10+25*pi)*3
    volume -= (14*6+9*pi)*11+49*pi*20
    return volume, ((-10,-10,0),(42,10,20)), samples(points,contains)


def enclosure():
    """The floor and walls stay intact except for the side port and boss bores."""
    points = [(0,0,z) for z in (1,3,14,29)]
    points += [(x,y,z) for cx,y in ((-30,-15),(30,15))
               for z in (1,3,13,16) for x in (cx,cx+2,cx+4)]
    points += [(39,y,z) for y in (0,7,10,20) for z in (9,12,15,20,25)]
    points += [(39,24,10),(37,23,10),(-39,0,15),(41,0,15)]
    def contains(x,y,z):
        wall = (rounded(x,y,80,50,6) and
                (z<2 or not rounded(x,y,76,46,4)))
        post = (2<z<14 and any(1.25<hypot(x-cx,y-cy)<3.5
                               for cx,cy in ((-30,-15),(30,15))))
        return (wall or post) and not (x>36 and abs(y)<8 and 11<z<19)
    outer = 80*50-(4-pi)*36
    inner = 76*46-(4-pi)*16
    volume = outer*30-inner*28+2*pi*(3.5**2-1.25**2)*12-2*16*8
    return volume, ((-40,-25,0),(40,25,30)), samples(list(dict.fromkeys(points)),contains)


def duct():
    """The taper, wall thickness and flange holes have distinct local checks."""
    points = [(x,y,z) for z in (3,15,27) for x,y in
              ((0,0),(0,9),(0,11),(0,15),(0,19),(18,0),(22,0),(27,0),(32,0))]
    # Filter out points exactly on a sloping face.
    points = [p for p in points if all(abs(v)>0.05 for v in
              (abs(p[0])-(30-p[2]/3),abs(p[0])-(28-p[2]/3),
               abs(p[1])-(20-p[2]/3),abs(p[1])-(18-p[2]/3)))]
    for z,cx,cy in ((-2,32,22),(32,22,12)):
        for sx in (-1,1):
            for sy in (-1,1):
                points.extend(((sx*cx,sy*cy,z),(sx*(cx-2.5),sy*cy,z)))
        points += [(0,0,z),(0,cy,z),(cx,0,z)]
    def contains(x,y,z):
        if 0<z<30:
            return (abs(x)<30-z/3 and abs(y)<20-z/3 and
                    (abs(x)>28-z/3 or abs(y)>18-z/3))
        cx,cy,ox,oy,ix,iy = (32,22,35,25,28,18) if z<0 else (22,12,25,15,18,8)
        return (abs(x)<ox and abs(y)<oy and (abs(x)>ix or abs(y)>iy)
                and hypot(abs(x)-cx,abs(y)-cy)>2)
    wall = 30/6*(60*40+40*20+100*60-56*36-36*16-92*52)
    volume = wall+4*(70*50-56*36+50*30-36*16)-8*pi*4*4
    return volume, ((-35,-25,-4),(35,25,34)), samples(points,contains)


def bracket():
    """An L-section with an internal fillet and holes normal to different faces."""
    points = [(x,y,z) for y in (-15,15,0) for x,z in
              ((3,20),(3,24),(25,3),(29.5,3),(30,10),(7,7),(6.2,6.2),
               (7.8,7.8),(2,2),(3,28),(39,3))]
    def contains(x,y,z):
        material = ((x<6 or z<6) or
                    (x<8 and z<8 and hypot(x-8,z-8)>2))
        cut = any((z<6 and hypot(x-25,y-cy)<4) or
                  (x<6 and hypot(z-20,y-cy)<3) for cy in (-15,15))
        return material and not cut
    volume = (40*6+6*24+(1-pi/4)*4)*60-2*pi*(16+9)*6
    return volume, ((0,-30,0),(40,30,30)), samples(points,contains)


def assembly():
    """Check the occurrence locations, four open bores and two separate plates."""
    points = [(x+dx,y,z) for x in (-30,30) for y in (-20,20)
              for dx in (0,4,7) for z in (-13,0,13)]
    points += [(0,0,-13),(0,0,0),(0,0,13),(41,0,13)]
    def contains(x,y,z):
        radial = min(hypot(x-cx,y-cy) for cx in (-30,30) for cy in (-20,20))
        plate = 10<abs(z)<16 and abs(x)<40 and abs(y)<30 and radial>2.5
        spacer = abs(z)<10 and 2.5<radial<6
        return plate or spacer
    volume = 2*(80*60-4*pi*2.5**2)*6+4*pi*(6**2-2.5**2)*20
    return volume, ((-40,-30,-16),(40,30,16)), samples(points,contains)


def cases():
    """Each case uses a different practical part or assembly, not a size variant."""
    for name,description,oracle,source,count in (
        ("bolted-flange","Revolved hub and bore with six chamfered bolt entrances.",flange,"bolted_flange",1),
        ("vent-plate","Rounded plate, eighteen through-cut vents, all upper rims chamfered.",vents,"vent_plate",1),
        ("slotted-mounting-link","Raised slot collar and bored tower joined to a capsule base.",link,"slotted_mounting_link",1),
        ("electronics-enclosure","Rounded shell with bored standoffs and a side connector opening.",enclosure,"plastic_enclosure",1),
        ("flanged-duct","Hollow loft joined to two flanges with independent bolt grids.",duct,None,1),
        ("angle-bracket","Named sketch faces, internal fillet and orthogonal bolt rows.",bracket,"bracket",1),
        ("fixture-assembly","Nested fixture with drilled plates and four linked spacers.",assembly,None,6),
    ):
        yield Case("composite_models/"+name,description,*oracle(),
                   origin=CATALOG+source if source else "New composite qualification model",
                   solids=count)
