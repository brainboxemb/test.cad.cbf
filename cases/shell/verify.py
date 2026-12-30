"""Open the merged top of three joined boxes. Check the remaining wall, floor and the selected number of holes.

---
rules: [SHELL-02, PATTERN-03]
"""

from math import pi

from cases.spec import Case


def cases():
    """Three source faces refer to one opening; floor cuts affect only the floor."""
    for chosen in ("left","middle","right"):
        for thickness in (1,2):
            for count in (2,3):
                t = thickness
                z = -5+t/2
                probes = [
                    ((-30+t/2,0,0),True),
                    ((-30+t+0.2,0,0),False),
                    ((30-t/2,0,4.8),True),
                    ((0,10-t/2,4.8),True),
                    ((0,0,4.8),False),
                    ((-10,0,z),True),
                    ((-10,0,-5+t+0.2),False),
                ]
                for i,x in enumerate((-20,0,20)):
                    probes += [
                        ((x,0,z),i>=count),
                        ((x,2.4,z),True),
                        ((x,0,0),False),
                    ]
                volume = 12000-(60-2*t)*(20-2*t)*(10-t)-count*pi*4*t
                yield Case(
                    f"shell/{chosen}-t{t}-holes{count}",
                    "Open all of the merged top and drill exactly the requested holes through the floor.",
                    volume,((-30,-10,-5),(30,10,5)),tuple(probes),
                    "CBF SHELL-02 extended to three faces and subsequent pattern cut",solids=1,
                )
