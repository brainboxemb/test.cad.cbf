"""Adapt selected CBPF native regressions to the public CBF model API."""

from math import cos, sin, pi
from cases.spec import Case
from cases.edges import rim_volume

OLD = "CBPF tests/integration/forge/"


def cases():
    """Geometry checks retained from earlier circular, composite and root cases."""
    for count in (4,6,8):
        for diameter in (4,6):
            r = diameter/2
            source = f"""from cbf import Cylinder, Circular, Edges
disc = Cylinder(d=60, h=10)
hole = Cylinder(d={diameter}, h=20).move(x=20)
holes = hole.pattern(Circular({count}))
part = disc - holes
part = part.chamfer(1, Edges.between(disc.top, holes.side))
model = part.chamfer(1, Edges.between(disc.bottom, holes.side))
"""
            probes = []
            for i in range(count):
                x,y = 20*cos(2*pi*i/count),20*sin(2*pi*i/count)
                probes += [((x+r+0.2,y,z),False) for z in (-4.8,4.8)]
                probes += [((x+r+0.2,y,0),True),((x,y,0),False)]
            yield Case(
                f"regression/circular-{count}-d{diameter}", "Both rims of every bore are chamfered.",
                source, pi*30**2*10-count*(pi*r*r*10+2*rim_volume(r,"chamfer")),
                ((-30,-30,-5),(30,30,5)), tuple(probes),
                OLD+"test_direct_hole_pattern_native.py", solids=1,
            )
    for count in (2,3,4):
        source = f"""from cbf import Box, Cylinder, Cone, Linear
plate = Box(80, 40, 10)
straight = Cylinder(d=3, h=2.5).move(x=-24,z=4.75)
tip = Cone(d=2, top_d=3, h=0.5).move(x=-24,z=3.25)
tool = straight + tip
model = plate - tool.pattern(Linear({count}, x=16))
"""
        probes = []
        for i in range(count):
            x = -24+16*i
            probes += [((x,0,4),False),((x,0,2.9),True),
                       ((x+1.3,0,3.1),True),((x+1.3,0,4),False)]
        removed = pi*1.5**2*1.5 + pi*0.5*(1+1.5+2.25)/3
        yield Case(
            f"regression/composed-blind-{count}", "Every copy has a tapered floor and uncut stock below.",
            source, 32000-count*removed, ((-40,-20,-5),(40,20,5)), tuple(probes),
            OLD+"test_composed_cut_pattern_native.py", solids=1,
        )
    for op in ("chamfer","fillet"):
        source = f"""from cbf import Box, Edges
base = Box(20,20,10)
lip = Box(10,10,10).move(x=10,z=10)
model = (base + lip).{op}(1, Edges.between(base.top, lip.left))
"""
        # Lip touches the top over x=5..10, y=-5..5. Its left root is 10 mm long.
        added = 10*(0.5 if op=="chamfer" else 1-pi/4)
        yield Case(
            f"regression/join-root-{op}", "Add material at the selected concave root, not the opposite edge.",
            source, 5000+added, ((-10,-10,-5),(15,10,15)),
            (((4.9,0,5.1),True),((4,0,5.5),False),((5.1,0,5.1),True),
             ((4.9,0,6.1),False)),
            OLD+"test_boolean_join_edges_native.py", solids=1,
        )
    yield Case(
        "regression/refuse-missing-edge", "Refuse a removed face instead of selecting another edge.",
        """from cbf import Box, Edges
plate = Box(60,40,10)
model = (plate - Box(20,60,20).move(x=30)).fillet(1, Edges.between(plate.top, plate.right))
""", origin="CBF EDGE-01", error="No edge found",
    )
