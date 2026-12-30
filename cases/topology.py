"""Merged coplanar faces, then split them and select their surviving edges."""

from cases.spec import Case


def cases():
    """The middle face's original sampling point may be removed by the slot."""
    for chosen in ("left", "middle", "right"):
        for slot in (False, True):
            for rotated in (False, True):
                lines = [
                    "from cbf import Box, Edges",
                    "left = Box(20, 20, 10).move(x=-20)",
                    "middle = Box(20, 20, 10)",
                    "right = Box(20, 20, 10).move(x=20)",
                    "part = (left + middle) + right",
                ]
                if slot:
                    lines.append("part = part - Box(4, 30, 4).move(z=5)")
                if rotated:
                    lines.append("part = part.rotate(z=90)")
                lines.append(f"model = part.chamfer(0.5, Edges.around({chosen}.top))")
                # A 0.5 mm chamfer on a rectangle removes (L+W)*d²-4*d³/3.
                d = 0.5
                removed = 2*((28+20)*d*d-4*d**3/3) if slot else (60+20)*d*d-4*d**3/3
                volume = 12000 - (4*20*2 if slot else 0) - removed
                points = [((-29.9,0,4.9),False),((29.9,0,4.9),False),
                          ((-20,9.9,4.9),False),((20,9.9,4.9),False),
                          ((-20,0,4.9),True),((20,0,4.9),True)]
                if slot:
                    points += [((-2.1,0,4.9),False),((2.1,0,4.9),False),((0,0,4),False),
                               ((-3,0,4.9),True),((3,0,4.9),True)]
                if rotated:
                    points = [((-20-y,x+20,z),inside) for (x,y,z),inside in points]
                bounds = ((-30,-10,-5),(-10,50,5)) if rotated else ((-30,-10,-5),(30,10,5))
                yield Case(
                    f"topology/merged-{chosen}-slot{int(slot)}-z{90 if rotated else 0}",
                    "All surviving pieces of the merged top must be selected.",
                    "\n".join(lines)+"\n", volume, bounds, tuple(points), solids=1,
                )
