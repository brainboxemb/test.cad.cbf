"""Two identical rows are mirrored. The named row and rim alone receive a chamfer; the other row must stay sharp.

---
rules: [PATTERN-03, MIRROR-02]
"""

from math import pi
from cases.spec import Case
from cases.edges.verify import rim_volume


def cases():
    """One row receives chamfers; the other row must remain untouched."""
    for count in (2, 3, 4):
        for face, sign in (("top", 1), ("bottom", -1)):
            for chosen in ("row", "image"):
                for rotated in (False, True):
                    points = []
                    for i in range(count):
                        for row_sign, name in ((1,"row"),(-1,"image")):
                            x,y = -30+i*20, row_sign*12
                            for s in (-1,1):
                                px,py = x+3.2,y
                                if rotated:
                                    px,py = -py,px
                                points.append(((px,py,s*4.8), not (name == chosen and s == sign)))
                            px,py = (-y,x) if rotated else (x,y)
                            points.append(((px,py,0),False))
                    bounds = ((-30,-50,-5),(30,50,5)) if rotated else ((-50,-30,-5),(50,30,5))
                    yield Case(
                        f"patterns/mirror-row{count}-{chosen}-{face}-z{90 if rotated else 0}",
                        "Select the complete named row, never the equal mirrored row.",
                        60000-2*count*pi*9*10-count*rim_volume(3,"chamfer"),
                        bounds, tuple(points), "CBF MIRROR-02 and PATTERN-03 extended", solids=1,
                    )
