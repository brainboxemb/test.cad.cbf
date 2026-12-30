"""A reduced CBPF worktop regression with revolved bores and diagonal slots."""

from math import pi, sqrt

from cases.spec import Case


def cases():
    """Four revolved bores, four diagonal through slots and two types of chamfer."""
    for height in (8,10,12):
        for bevel in (0.5,1):
            for corner in (2,4):
                source = f"""from cbf import Anchor, Axis, Box, Circular, Edges, Outline, Plane, Rectangular, Sketch, Slot
board = Box(220,180,{height},anchor=Anchor.BOTTOM)
with Sketch(Plane.XZ) as half:
    Outline(0,-1).right(3).up({height+1-bevel}).line_by({bevel+1},{bevel+1}).left({4+bevel}).close()
bore = half.revolve(Axis.Y)
bores = bore.pattern(Rectangular(2,2,x=190,y=60,centered=True))
with Sketch(board.top) as profile:
    Slot(28,8).at(25,25).rotate(45)
slots = profile.extrude(through_all=True).pattern(Circular(4))
part = board.chamfer({corner},Edges.along(Axis.Z)) - bores - slots
model = part.chamfer({bevel},Edges.between(board.top,slots.side))
"""
                d = bevel
                h = height
                # A top chamfer of depth d expands a round hole from r to r+d.
                # A stadium has perimeter 2*straight_length + 2*pi*radius;
                # its parallel cross-section gains perimeter*s + pi*s^2.
                bore_volume = pi*9*h+pi*(3*d*d+d**3/3)
                slot_area = 20*8+pi*16
                slot_perimeter = 40+8*pi
                slot_volume = slot_area*h+slot_perimeter*d*d/2+pi*d**3/3
                volume = (220*180-2*corner**2)*h-4*(bore_volume+slot_volume)
                probes = []
                for x in (-95,95):
                    for y in (-30,30):
                        probes += [
                            ((x,y,h/2),False),
                            ((x+3+d/5,y,h/2),True),
                            ((x+3+d/5,y,h-d/5),False),
                            ((x+3+2*d,y,h-d/5),True),
                        ]
                # Each slot points along its radial diagonal. Check the center,
                # the sides before and after the bevel, and a point beyond an end.
                for sx,sy in ((1,1),(-1,1),(-1,-1),(1,-1)):
                    x,y = 25*sx,25*sy
                    ux,uy = sx/sqrt(2),sy/sqrt(2)
                    nx,ny = -uy,ux
                    probes += [
                        ((x,y,h/2),False),
                        ((x+12*ux,y+12*uy,h/2),False),
                        ((x+16*ux,y+16*uy,h/2),True),
                        ((x+(4+d/5)*nx,y+(4+d/5)*ny,h/2),True),
                        ((x+(4+d/5)*nx,y+(4+d/5)*ny,h-d/5),False),
                        ((x+(4+2*d)*nx,y+(4+2*d)*ny,h-d/5),True),
                    ]
                for sx,sy in ((1,1),(-1,1),(-1,-1),(1,-1)):
                    probes += [
                        ((sx*(110-corner/4),sy*(90-corner/4),h/2),False),
                        ((sx*(110-corner),sy*(90-corner),h/2),True),
                    ]
                yield Case(
                    f"worktop/h{h}-b{str(d).replace('.','p')}-c{corner}",
                    "All bores, diagonal slots, slot rims and stock corners match the analytical geometry.",
                    source,volume,((-110,-90,0),(110,90,h)),tuple(probes),
                    "CBPF tests/integration/forge/test_combined_worktop_geometry.py",solids=1,
                )
