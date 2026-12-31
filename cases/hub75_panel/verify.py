"""Fixed purchased HUB75 geometry from the retained v2 source.

---
rules: [BOX-01, DRAFT-01, TAPER-01, EXTRUDE-01, HOLE-01, HOLE-02, COMPONENT-02, SAVE-01]
"""
from cases.spec import Case, NativeAssembly, Part

SOURCE = "https://github.com/brainboxemb/catalog.cad.cbpf/tree/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/components/hub75_panel/"
HOUSING = Part("Housing",321824.066089855,
               ((-79.85,-159.855,0),(79.85,159.855,17.5)))
PARTS = (
    HOUSING,
    Part("Data lower",2768.860728,((-13.95,-118.25,2.63),(13.95,-108.75,13.27))),
    Part("Data upper",2768.860728,((-13.95,108.75,2.63),(13.95,118.25,13.27))),
    Part("Power",1820,((20.449375,-41.971,3),(33.449375,-21.971,10))),
    Part("Down upper",5.53896,((-42.2,105.94,2),(-33.8,121.06,2.1))),
    Part("Down lower",5.53896,((-42.2,-127.07658975,2),(-33.8,-111.95658975,2.1))),
    Part("Right upper",7.85,((37.3734375,34.96375,2),(55.3734375,44.96375,2.1))),
    Part("Right lower",7.85,((37.3734375,-124.51658975,2),(55.3734375,-114.51658975,2.1))),
)


def housing_probes():
    """Measure all 24 original bore regions, bay profiles, pins and taper."""
    points = []
    for x in (-72,72):
        for y in (-152,0,152):
            for z in (2.1,8,14.9):
                points.extend((((x,y,z),False),((x+1.4,y,z),False),((x+1.6,y,z),True)))
            points.extend((((x,y,1.9),True),((x,y,15.1),False),
                           ((x+3.8,y,14.9),True),((x+4.5,y,14.1),False),
                           ((x+4.5,y,13.6),True)))
    for x,y in ((-72,-141),(72,-141),(72,11),(-72,-11),(-72,141),(72,141)):
        for z in (2.1,11.9):
            points.extend((((x,y,z),False),((x-1.15,y,z),False),((x-1.35,y,z),True)))
        points.extend((((x,y,1.9),True),((x-4.9,y,12.1),False),
                       ((x-5.1,y,12.1),True),((x-4.9,y,11.9),True)))
    for y in (-120,-40,40,120):
        points.extend((((0,y,1.9),True),((0,y,2.1),False),
                       ((60,y,13),False),((70,y,9),True)))
    for y in (-80,0,80):
        points.extend((((0,y,10),True),((0,y+8.5,10),False),((25,y+8.5,10),True)))
    for x,y in ((75,110),(-75,-110)):
        points.extend((((x,y,17.4),True),((x,y,17.6),False),((x+1.6,y,16),False)))
    for sign in (-1,1):
        points.extend((((sign*79.65,50,1),True),((sign*79.95,50,1),False),
                       ((sign*78.8,50,14.4),False),((sign*78.4,50,14.4),True),
                       ((0,sign*159.65,1),True),((0,sign*159.95,1),False),
                       ((0,sign*158.8,14.4),False),((0,sign*158.4,14.4),True)))
    return tuple(points)


def detail_probes():
    """Distinguish both connector recesses, power connector and four marks."""
    points = []
    for y in (-113.5,113.5):
        points.extend((((0,y,12.8),True),((0,y,13.1),False),
                       ((12,y,13.1),True),((14.1,y,8),False)))
    points.extend((((26.949375,-31.971,9.9),True),((26.949375,-31.971,10.1),False),
                   ((33.55,-31.971,5),False)))
    for x,y in ((-38,113.5),(-38,-119.51658975),(46.3734375,39.96375),
                (46.3734375,-119.51658975)):
        points.extend((((x,y,2.05),True),((x,y,2.15),False)))
    return tuple(points)


def cases():
    """Both catalog variants and native hole/taper controls; no adjustable dimensions."""
    yield Case("hub75_panel/basic","Original fixed upright clearance envelope.",
               740336.4615,((-79.85,-7.25,0),(79.85,7.25,319.71)),
               (((0,0,159.855),True),((79.8,0,159),True),((79.9,0,159),False),
                ((0,7.2,159),True),((0,7.3,159),False),((0,0,319.8),False)),
               solids=1,tolerance=0.01,origin=SOURCE,
               native_assembly=NativeAssembly("Hub75Panel",(),(),
                   ((1,0,0,0),(0,0,-1,7.25),(0,1,0,159.855)),
                   (("box",1),)))
    for name in ("housing","housing-native-holes","detailed","detailed-native-holes","detailed-tapered"):
        detail = name.startswith("detailed")
        parts = PARTS if detail else ()
        counts = (("hole",18 if name.endswith("native-holes") else 0),)
        if not name.endswith("tapered"):
            counts += (("loft",0),)
        walls = tuple((x,y,1.5,2,15) for x in (-72,72) for y in (-152,0,152))
        yield Case("hub75_panel/"+name,
                   "Complete fixed housing with original ordered supports and bore geometry.",
                   sum(p.volume for p in PARTS) if detail else HOUSING.volume,
                   HOUSING.bounds,housing_probes()+(detail_probes() if detail else ()),
                   solids=8 if detail else 1,tolerance=0.05,origin=SOURCE,
                   parts=parts,native_assembly=NativeAssembly("Hub75Panel",(),(),feature_counts=counts),
                   cylindrical_walls=walls)
