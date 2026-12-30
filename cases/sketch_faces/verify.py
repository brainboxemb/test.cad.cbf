"""An extruded named outline gains a hole and post. Check the selected corner and all three untouched corners after booleans and rotation.

---
rules: [FACE-01, EDGE-01]
"""

from math import pi

from cases.spec import Case

CORNERS = (
    ("sw", "south", "west", -1, -1),
    ("se", "south", "east", 1, -1),
    ("ne", "north", "east", 1, 1),
    ("nw", "north", "west", -1, 1),
)


def cases():
    """Only the edge between the two named sketch segments may be finished."""
    for height in (5,10):
        for corner,_,_,sx,sy in CORNERS:
            for operation in ("chamfer","fillet"):
                for rotated in (False,True):
                    probes = [
                        ((x*19.85,y*9.85,height/2), (x,y) != (sx,sy))
                        for _,_,_,x,y in CORNERS
                    ]
                    probes += [
                        ((sx*18,sy*8,height/2),True),
                        ((0,0,height/2),False),
                        ((4,0,height/2),True),
                        ((12,0,height+1),True),
                        ((0,0,height+1),False),
                    ]
                    if rotated:
                        probes = [((-y,x,z),inside) for (x,y,z),inside in probes]
                    area = 2 if operation == "chamfer" else 4*(1-pi/4)
                    bounds = ((-10,-20,0),(10,20,height+2)) if rotated else ((-20,-10,0),(20,10,height+2))
                    yield Case(
                        f"sketch_faces/h{height}-{corner}-{operation}-z{90 if rotated else 0}",
                        "Preserve segment identity through booleans and rotation; modify only the chosen corner.",
                        800*height-9*pi*height+72-area*height, bounds, tuple(probes),
                        "CBF FACE-01 extended with join/cut and local controls", solids=1,
                    )
