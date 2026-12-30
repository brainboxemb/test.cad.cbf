"""Check the new feature-step API with useful parts and native edit sequences.

---
rules: [PATTERN-07, PATTERN-08, PARAMETER-01, RECT-02, EDGE-04]
"""
from math import cos, hypot, pi, sin, sqrt

from cases.spec import Case, Edit

SOURCE = "https://github.com/brainboxemb/lib.py.cad.cbf/pull/61"


def sample(points, contains):
    """Deduplicate locations and evaluate the independent geometric predicate."""
    return tuple((p, contains(*p)) for p in dict.fromkeys(points))


def bolt_centers(count):
    """The first hole is at +X; the rest cover a full turn."""
    return [(35*cos(2*pi*i/count),35*sin(2*pi*i/count)) for i in range(count)]


def flange(count):
    """Check all current and obsolete bolt locations and the stepped entrances."""
    centers = bolt_centers(count)
    points = []
    for n in (3,4,6,8):
        for cx,cy in bolt_centers(n):
            for dx,z in ((0,-4),(0,6),(4,-4),(4,6),(6.4,6),
                         (6.4,7.8),(7.2,7.8)):
                point = (cx+dx,cy,z)
                # Omit exact boundary positions in any state of the pattern.
                threshold = 3 if z<3 else 6+max(0,z-7)
                if all(abs(hypot(point[0]-x,point[1]-y)-threshold)>0.05
                       for x,y in centers):
                    points.append(point)
    points += [(0,0,0),(13,0,15),(23,0,15),(49,0,0),(51,0,0)]
    def contains(x,y,z):
        radial = hypot(x,y)
        stock = 12<radial<(50 if z<8 else 22) and -8<z<20
        radius = 3 if z<3 else 6+max(0,z-7)
        return stock and not (z<8 and any(hypot(x-cx,y-cy)<radius for cx,cy in centers))
    body = pi*((50**2-12**2)*16+(22**2-12**2)*12)
    cut = pi*(3**2*11+6**2*5+6+1/3)
    return body-count*cut, ((-50,-50,-8),(50,50,20)), sample(points,contains)


def heatsink(rows):
    """Every pin and its root fillet must follow the actual grid row count."""
    centers = [(x,-21+14*j) for x in (-24,-8,8,24) for j in range(rows)]
    points = [(x+dx,y,z) for x in (-24,-8,8,24) for y in (-21,-7,7,21)
              for dx,z in ((0,10),(2.8,10),(3.3,10),(3.1,3.2),
                           (3.8,3.2),(3.8,4.2),(0,2.5))]
    points += [(0,0,0),(0,0,10),(41,0,0)]
    def contains(x,y,z):
        if abs(x)<40 and abs(y)<30 and -3<z<3:
            return True
        radius = 3
        if 3<z<4:
            radius += 1-sqrt(1-(4-z)**2)
        return 3<z<21 and any(hypot(x-cx,y-cy)<radius for cx,cy in centers)
    root = 2*pi*(3*(1-pi/4)+5/6-pi/4)
    volume = 80*60*6+len(centers)*(pi*9*18+root)
    return volume, ((-40,-30,-3),(40,30,21)), sample(points,contains)


def tooling_plate(single_row=False, bottom_finish=True):
    """Both finished rims on retained holes; all suppressed locations remain solid."""
    positions = [(x,y) for x in (-35,-15,5,25) for y in (-25,0,25)]
    retained = [p for p in positions if p[0]!=-15 and p[1]!=0
                and (not single_row or p[1]==-25)]
    points = [(x+dx,y,z) for x,y in positions
              for dx,z in ((0,0),(4.4,5.8),(5.2,5.8),(4.15,-5.8),
                           (4.4,-5.8),(4.4,0))]
    points += [(0,36,0),(51,0,0)]
    def contains(x,y,z):
        radius = 4+max(0,z-5,-z-5.5 if bottom_finish else 0)
        return (abs(x)<50 and abs(y)<40 and abs(z)<6 and
                all(hypot(x-cx,y-cy)>radius for cx,cy in retained))
    cut = pi*(16*12+4+1/3+(4*0.5**2+0.5**3/3 if bottom_finish else 0))
    return 100*80*12-len(retained)*cut, ((-50,-40,-6),(50,40,6)), sample(points,contains)


def mounting_posts():
    """The bores are blind at the plate face; every post has the same wall."""
    centers = (-30,-10,10,30)
    points = [(x+dx,0,z) for x in centers for dx in (0,2,3,5,7)
              for z in (0,4,14)]
    points += [(0,12,0),(0,12,10)]
    def contains(x,y,z):
        if abs(x)<40 and abs(y)<15 and abs(z)<3:
            return True
        return 3<z<15 and any(2.5<hypot(x-cx,y)<6 for cx in centers)
    return 80*30*6+4*pi*(36-2.5**2)*12, ((-40,-15,-3),(40,15,15)), sample(points,contains)


def rounded_rim(radius):
    """A top chamfer reduces the section by an exact inward parallel offset."""
    points = [(sx*x,sy*y,z) for sx in (-1,1) for sy in (-1,1)
              for x,y in ((39.6,0.2),(39,0.2),(38,17),(36,16),(33,16),
                          (35,12),(37,14),(0.2,19.6),(0.2,19))
              for z in (0.5,5,9.8)]
    def distance(x,y,z):
        inset = max(0,z-9)
        r = radius-inset
        return hypot(max(abs(x)-(40-radius),0),max(abs(y)-(20-radius),0))-r
    points = [p for p in points if abs(distance(*p))>0.05]
    points += [(0,0,5),(41,0,5)]
    perimeter = 2*(120-4*radius)+2*pi*radius
    volume = (3200-(4-pi)*radius**2)*10-perimeter/2+pi/3
    return volume, ((-40,-20,0),(40,20,10)), sample(points,lambda x,y,z: distance(x,y,z)<0)


def cases():
    """The expected feature list is separate from the independent geometry."""
    yield Case("feature_chains/counterbored-flange",
               "Repeat all three bolt steps; changing count must move all bores and entrances.",
               *flange(4),origin=SOURCE,solids=1,feature_steps=(3,),
               edits=tuple(Edit("bolt_count",str(n),*flange(n)) for n in (6,3,8,4)))
    yield Case("feature_chains/pin-fin-heatsink",
               "Repeat joined pins and root fillets; growing the grid must add finished pins.",
               *heatsink(3),origin=SOURCE,solids=1,feature_steps=(2,),
               edits=tuple(Edit("rows",str(n),*heatsink(n)) for n in (4,2,3)))
    yield Case("feature_chains/nested-tooling-plate",
               "Repeat a finished row, preserve suppression and select all bottom rims.",
               *tooling_plate(),origin=SOURCE,solids=1,feature_steps=(2,None))
    for name,description,steps in (
        ("mounting-posts-body-tool","A hollow tool uses the supported fixed-count fallback.",()),
        ("mounting-posts-explicit-tool","Explicit feature repetition of a hollow tool; documented MitCAD limit.",(1,)),
        ("mounting-posts-steps","Join and cut steps should repeat together rather than copy a composite tool.",(2,)),
    ):
        yield Case("feature_chains/"+name,description,*mounting_posts(),origin=SOURCE,
                   solids=1,feature_steps=steps)
    yield Case("feature_chains/rounded-rim",
               "Radius changes must preserve the native rounded rectangle and selected upper rim.",
               *rounded_rim(10),origin=SOURCE,solids=1,
               edits=tuple(Edit("radius",f"{r} mm",*rounded_rim(r)) for r in (5,15,10)))


    # Diagnostic variants of the same tooling plate, not additional designs.
    for name, description, single_row, bottom_finish, steps in (
        ("nested-tooling-row-before", "Repeat the first top chamfer, then select bottom rims.",
         True, True, (2,)),
        ("nested-tooling-row-after", "Repeat only the cut; select both rims afterwards.",
         True, True, (1,)),
        ("nested-tooling-row-explicit", "Three separate holes and finishes, no pattern.",
         True, True, ()),
        ("nested-tooling-unfinished", "Stop before selecting bottom rims of the nested pattern.",
         False, False, (2, None)),
        ("nested-tooling-explicit", "Six separate holes and finishes, no pattern.",
         False, True, ()),
    ):
        yield Case("feature_chains/"+name, description,
                   *tooling_plate(single_row,bottom_finish), origin=SOURCE,
                   solids=1, feature_steps=steps)
    yield Case("feature_chains/counterbored-flange-fresh-six",
               "Fresh six-hole flange, built with separate cuts and chamfers.",
               *flange(6), origin=SOURCE, solids=1)
    yield Case("feature_chains/pin-fin-heatsink-fresh-four",
               "Fresh four-row heatsink, with every pin joined and finished independently.",
               *heatsink(4), origin=SOURCE, solids=1)
