"""Verify catalog-inspired parts by independent cross-sections and material probes.

---
rules: [REVOLVE-01, LOFT-01, SHELL-01, EDGE-04, THROUGH-02, PATTERN-03, COMPONENT-02]
"""
from math import cos, hypot, pi, sin

from cases.spec import Case, Edit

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

    yield Case("composite_models/mft-straight-coupler",
               "Edit the rail wall thickness while preserving the print-ready arc-and-roof holes.",
               *straight_coupler(5), origin=MFT_SOURCE, solids=1,
               edits=tuple(Edit("wall",f"{w} mm",*straight_coupler(w)) for w in (7,3,5)))
    yield Case("composite_models/mft-corner-support",
               "Two frame windows with chamfered upper rims and two orthogonal bolt rows.",
               *corner_support(), origin=MFT_SOURCE, solids=1)
    yield Case("composite_models/cross-drilled-manifold",
               "Intersecting flow passages, four counterbores and two selected axial chamfers.",
               *manifold(), origin="New composite qualification model", solids=1)
    yield Case("composite_models/mft-frame-assembly",
               "Asymmetric T-slot rail geometry and hole stations must rotate with the linked occurrence.",
               *mft_assembly(), origin=MFT_SOURCE, solids=5)


MFT_SOURCE = "https://github.com/brainboxemb/catalog.cad.cbpf/tree/main/models/assemblies/simple_mft_assembly"


def straight_coupler(wall):
    """L-section area minus four arc-and-roof clearances through the wall."""
    holes = ((-47,4.25),(47,4.25),(-22,3.3),(22,3.3))
    points = []
    for station,radius in holes:
        for dy,dz in ((0,0),(0,-0.8*radius),(0,1.15*radius),
                      (0,1.5*radius),(0.8*radius,0.9*radius),(1.2*radius,0)):
            points.append((wall/2,station+dy,19.5+dz))
    points += [(-8,0,3),(-8,0,10),(wall/2,0,19),
               (wall+0.3,0,19),(-17.8,0,0.2),(-17.8,0,3),
               (wall-0.1,0,32.9),(wall/2,56,19)]
    def contains(x,y,z):
        stock = (abs(y)<55 and -18<x<wall and 0<z<33
                 and (x>0 or z<6)
                 and x+z>-17 and (x>=0 or x-z>-23) and x-z<wall-1
                 and x+z<wall+32)
        for station,radius in holes:
            u,v = y-station,z-19.5
            t = radius/2**0.5
            if (v<t and hypot(u,v)<radius) or (t<v<2*t and abs(u)<2*t-v):
                return stock and x<0
        return stock
    area = 106+33*wall
    hole_area = sum((3*pi/4+1)*radius**2 for _,radius in holes)
    return 110*area-wall*hole_area, ((-18,-55,0),(wall,55,33)), samples(points,contains)


def corner_support():
    """L-frame, two windows, rail seats, orthogonal holes and upper window chamfers."""
    points = [(x,y,z) for x,y in ((-8,20),(55,-8),(20,10),(60,10),(5,30),
                                (20,34),(20,60),(20,47),(38,60),(50,40),
                                (7.5,34),(7.5,60),(8.5,34),(31.5,34),
                                (32.5,34),(31.5,60),(32.5,60))
              for z in (3,12,23.8)]
    points += [(x,y,z) for x,y in ((4,34),(4,60),(55,10),(70,10))
               for z in (9,14,19)]
    def contains(x,y,z):
        frame = (0<x<80 and 0<y<80 and (x<40 or y<20) and 0<z<24)
        feet = (0<z<6 and ((-12<x<0 and 0<y<80) or
                           (-12<y<0 and 0<x<80)))
        bevel = max(0,z-23)
        window = any(abs(x-20)<12+bevel and abs(y-cy)<10+bevel for cy in (34,60))
        side = -2<x<10 and any(hypot(y-cy,z-14)<4 for cy in (34,60))
        front = -2<y<22 and any(hypot(x-cx,z-14)<4 for cx in (55,70))
        return (frame or feet) and not (window or side or front)
    volume = 4000*24+2*12*80*6-2*24*20*24
    volume -= 2*pi*16*(8+20)+2*(44+4/3)
    return volume, ((-12,-12,0),(80,80,24)), samples(list(dict.fromkeys(points)),contains)


def manifold():
    """Independent inclusion/exclusion of perpendicular bores and counterbores."""
    points = [(x,y,z) for x in (-30,-22,-9,0,9,22,30)
              for y,z in ((0,0),(0,8),(0,13),(7,0),(7,8),(15,0),(15,9.5),(15,10.5))]
    points += [(x,y,z) for cx in (-28,28) for y in (-18,18)
               for z in (-12,5,12) for x in (cx,cx+3.5,cx+5.5)]
    points += [(x,y,0) for x in (-34.8,-33,33,34.8) for y in (5,6.5,7.5)]
    def contains(x,y,z):
        stock = abs(x)<35 and abs(y)<25 and abs(z)<15
        axial_radius = 6+max(0,abs(x)-34)
        main = hypot(y,z)<axial_radius
        cross = hypot(x,z)<6
        port = z>0 and any(hypot(x-cx,y)<6 for cx in (-22,22))
        mount = any(hypot(x-cx,y-cy)<(5 if z>10 else 2.5)
                    for cx in (-28,28) for cy in (-18,18))
        return stock and not (main or cross or port or mount)
    radius = 6
    overlap = 16*radius**3/3
    channels = pi*radius**2*(70+50+2*15)-2*overlap
    mount = 4*pi*(2.5**2*25+5**2*5)
    bevel = 2*pi*(radius+1/3)
    return 70*50*30-channels-mount-bevel, ((-35,-25,-15),(35,25,15)), samples(list(dict.fromkeys(points)),contains)


def mft_assembly():
    """Check asymmetric local features after copying and rotating a linked rail."""
    points = []
    for center,sign in ((-45,1),(45,-1)):
        for x,z in ((2,18),(7,15),(-7,15),(0,10),(9,18),(-2,18)):
            points.append((center+sign*x,0,z))
        for y in (-32,20,32,-20):
            for x,z in ((0,7),(8,7),(0,10.5)):
                points.append((center+sign*x,sign*y,z))
    for x in (-20,0,20):
        for y in (-36,-12,12,36):
            points += [(x,y,26),(x+5,y,26)]
    for y in (-40,40):
        points += [(x,y,13) for x in (-25,-20,0,20,25)]
    points += [(0,0,13),(0,0,26),(0,0,33),(56,0,10)]
    def contains(x,y,z):
        for center,sign in ((-45,1),(45,-1)):
            u,v = sign*(x-center),sign*y
            if abs(u)<10 and abs(v)<50 and 0<z<20:
                slot = (-4<u<8 and 12<z<17) or (-1<u<5 and 17<z<20)
                bolt = any(hypot(v-cy,z-7)<2.5 for cy in (-32,20))
                return not(slot or bolt)
        if abs(x)<35 and abs(y)<50 and 20<z<32:
            return all(hypot(x-cx,y-cy)>4 for cx in (-20,0,20)
                       for cy in (-36,-12,12,36))
        if abs(x)<35 and 10<z<16 and min(abs(y-40),abs(y+40))<5:
            return all(hypot(x-cx,y-cy)>3 for cx in (-25,25) for cy in (-40,40))
        return False
    rail = (400-6*3-12*5)*100-2*pi*2.5**2*20
    beam = 70*10*6-2*pi*3**2*6
    worktop = (70*100-12*pi*4**2)*12
    return 2*rail+2*beam+worktop, ((-55,-50,0),(55,50,32)), samples(list(dict.fromkeys(points)),contains)
