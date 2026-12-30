"""Two overlapping pockets share a floor. A cutter's representative point may be outside the stock. Either surviving floor reference must select the same edge; QF-001 remains open.

---
rules: [EDGE-05, ARCH-EDGE-01]
"""

from cases.spec import Case


def cases():
    """Both source floor names must find the same surviving concave edge."""
    for x in (28,31,34,37):
        for a_first in (True,False):
            for chosen in ("a","b"):
                order = "a-first" if a_first else "b-first"
                # Both pockets have a floor at z=2. A removes 400 mm²; B adds
                # only its exclusive strip above y=10, clipped at x=30.
                # The selected 20 mm long concave edge adds a triangular wedge.
                width = 40-x
                volume = 24000-3*(400+10*width)+10
                bx = (x-10+30)/2
                probes = (
                    ((10.1,0,2.1),True),
                    ((10.8,0,2.8),False),
                    ((10.1,0,3.2),False),
                    ((20,-9.9,2.1),False),
                    ((20,0,2.1),False),
                    ((20,0,1.9),True),
                    ((bx,15,3),False),
                    ((bx,15,1.9),True),
                    ((0,0,4),True),
                )
                yield Case(
                    f"clipped_faces/x{x}-{order}-{chosen}",
                    "The surviving portion of either merged pocket floor must identify the same edge.",
                    volume,((-30,-20,-5),(30,20,5)),probes,
                    "CBF ARCH-EDGE-01 and SolidCraft merged-face sampling limitation",solids=1,
                )
