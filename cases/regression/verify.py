"""Port circular bores, composite cutters and joined roots from CBPF, plus refusal of a removed face. The migration document lists differences.

---
rules: [EDGE-01, EDGE-04, PATTERN-03]
"""

from math import cos, sin, pi
from cases.spec import Case
from cases.edges.verify import rim_volume

OLD = "CBPF tests/integration/forge/"


def cases():
    """Geometry checks retained from earlier circular, composite and root cases."""
    for count in (4,6,8):
        for diameter in (4,6):
            r = diameter/2
            probes = []
            for i in range(count):
                x,y = 20*cos(2*pi*i/count),20*sin(2*pi*i/count)
                probes += [((x+r+0.2,y,z),False) for z in (-4.8,4.8)]
                probes += [((x+r+0.2,y,0),True),((x,y,0),False)]
            yield Case(
                f"regression/circular-{count}-d{diameter}", "Both rims of every bore are chamfered.",
                pi*30**2*10-count*(pi*r*r*10+2*rim_volume(r,"chamfer")),
                ((-30,-30,-5),(30,30,5)), tuple(probes),
                OLD+"test_direct_hole_pattern_native.py", solids=1,
            )
    for count in (2,3,4):
        probes = []
        for i in range(count):
            x = -24+16*i
            probes += [((x,0,4),False),((x,0,2.9),True),
                       ((x+1.3,0,3.1),True),((x+1.3,0,4),False)]
        removed = pi*1.5**2*1.5 + pi*0.5*(1+1.5+2.25)/3
        yield Case(
            f"regression/composed-blind-{count}", "Every copy has a tapered floor and uncut stock below.",
            32000-count*removed, ((-40,-20,-5),(40,20,5)), tuple(probes),
            OLD+"test_composed_cut_pattern_native.py", solids=1,
        )
    for op in ("chamfer","fillet"):
        # Lip touches the top over x=5..10, y=-5..5. Its left root is 10 mm long.
        added = 10*(0.5 if op=="chamfer" else 1-pi/4)
        yield Case(
            f"regression/join-root-{op}", "Add material at the selected concave root, not the opposite edge.",
            5000+added, ((-10,-10,-5),(15,10,15)),
            (((4.9,0,5.1),True),((4,0,5.5),False),((5.1,0,5.1),True),
             ((4.9,0,6.1),False)),
            OLD+"test_boolean_join_edges_native.py", solids=1,
        )
    yield Case(
        "regression/refuse-missing-edge", "Refuse a removed face instead of selecting another edge.",
        origin="CBF EDGE-01", error="No edge found",
    )
