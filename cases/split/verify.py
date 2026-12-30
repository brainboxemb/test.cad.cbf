"""Cut a plate into two disconnected legs and split it again. The same holes and optional chamfers must survive either operation order.

---
rules: [SPLIT-01, SPLIT-02, CUT-04]
"""

from math import pi

from cases.edges.verify import rim_volume
from cases.spec import Case


def cases():
    """Changing the order of independent cuts and the split must preserve material."""
    for offset in (0,5,10):
        for side,sign in (("positive",1),("negative",-1)):
            for cut_first in (True,False):
                for finish in (False,True):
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
                        volume, ((low,-20,-5),(high,20,5)),
                        tuple(probes),
                    )
