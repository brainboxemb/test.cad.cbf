"""Split a two-piece solid, then keep and finish the holes in both surviving legs."""

from math import pi

from cases.edges import rim_volume
from cases.spec import Case


def cases():
    """Changing the order of independent cuts and the split must preserve material."""
    for offset in (0,5,10):
        for side,sign in (("positive",1),("negative",-1)):
            for cut_first in (True,False):
                for finish in (False,True):
                    lines = [
                        "from cbf import Box, Cylinder, Linear, Plane, Edges",
                        "plate = Box(60,40,10)",
                        "slot = Box(80,6,20)",
                        f"seed = Cylinder(d=4,h=20).move(x={20*sign},y=-12)",
                        "holes = seed.pattern(Linear(2,y=24))",
                        f"plane = Plane.YZ.offset({offset*sign})",
                    ]
                    if cut_first:
                        lines.append(f"part = (plate - slot - holes).split(plane).{side}")
                    else:
                        lines.append(f"part = (plate - slot).split(plane).{side} - holes")
                    lines.append("model = part.chamfer(1, Edges.between(plate.top, holes.side))" if finish else "model = part")
                    low,high = (offset,30) if sign == 1 else (-30,-offset)
                    probes = []
                    for y in (-12,12):
                        probes += [
                            ((20*sign,y,0),False),
                            ((20*sign,y+2.2,0),True),
                            ((20*sign,y+2.2,-4.8),True),
                            ((20*sign,y+2.2,4.8),not finish),
                            ((25*sign,y,0),True),
                            ((-25*sign,y,0),False),
                        ]
                    probes.append(((25*sign,0,0),False))
                    if offset:
                        probes.append(((sign*offset/2,10,0),False))
                    volume = (30-offset)*34*10-2*pi*4*10
                    if finish:
                        volume -= 2*rim_volume(2,"chamfer")
                    order = "cut-first" if cut_first else "split-first"
                    last = "chamfer" if finish else "raw"
                    yield Case(
                        f"split/offset{offset}-{side}-{order}-{last}",
                        "Both disconnected legs must retain the selected split side, holes and finish.",
                        "\n".join(lines)+"\n", volume, ((low,-20,-5),(high,20,5)),
                        tuple(probes),
                    )
