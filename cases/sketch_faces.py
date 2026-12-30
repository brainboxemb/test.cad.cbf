"""Named outline segments after extrusion, cut, join and rotation."""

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
        for corner,first,second,sx,sy in CORNERS:
            for operation in ("chamfer","fillet"):
                for rotated in (False,True):
                    lines = [
                        "from cbf import Box, Cylinder, Edges, Outline, Plane, Sketch",
                        "with Sketch(Plane.XY) as profile:",
                        '    Outline(-20,-10).right(40,name="south").up(20,name="east").left(40,name="north").close(name="west")',
                        f"plate = profile.extrude({height})",
                        f"hole = Cylinder(d=6,h={height+4}).move(z={height/2})",
                        f"post = Box(6,6,4).move(x=12,z={height})",
                        "part = plate - hole + post",
                    ]
                    if rotated:
                        lines.append("part = part.rotate(z=90)")
                    lines.append(
                        f'model = part.{operation}(2, Edges.between(plate.face("{first}"), plate.face("{second}")))'
                    )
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
                        "\n".join(lines)+"\n",
                        800*height-9*pi*height+72-area*height, bounds, tuple(probes),
                        "CBF FACE-01 extended with join/cut and local controls", solids=1,
                    )
