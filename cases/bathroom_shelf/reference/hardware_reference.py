"""Independent reconstruction of the catalog's thread-free guide hardware."""
from math import sqrt

import cadquery as cq

from cases.bathroom_shelf.reference.shelf_reference import placed

V=cq.Vector


def hex_prism(flats,length):
    """Centered hexagonal prism, along the installed Y axis."""
    r=flats/sqrt(3)
    points=[(r,0),(r/2,flats/2),(-r/2,flats/2),
            (-r,0),(-r/2,-flats/2),(r/2,-flats/2)]
    return cq.Workplane("XZ").polyline(points).close().extrude(length/2,both=True).val()


def hardware(kind,length=6.6):
    """Build the original fastener envelope, not a CBF model."""
    if kind=="bolt":
        head=cq.Solid.makeCylinder(3.5,4,V(0,-4,0),V(0,1,0))
        shaft=cq.Solid.makeCylinder(2,35.5,V(0,-0.5,0),V(0,1,0))
        return head.fuse(shaft).cut(hex_prism(3,3).translate((0,-3,0))).clean()
    if kind=="nut":
        blank=hex_prism(7,5)
        length=5
    else:
        length=length if kind=="sleeve" else 1
        radius=4 if kind=="sleeve" else 6
        blank=cq.Solid.makeCylinder(radius,length,V(0,-length/2,0),V(0,1,0))
    bore=cq.Solid.makeCylinder(2.15,length+2,V(0,-length/2-1,0),V(0,1,0))
    return blank.cut(bore).clean()


def complete(mode,travel):
    """All original printed parts and four fixed six-piece guide stacks."""
    shapes=placed(mode,travel)
    parts={name:hardware(name) for name in ("bolt","sleeve","washer","nut")}
    for side,y in (("L",-65),("R",65)):
        for i,(x,z) in enumerate(((86,-106),(93.5,-76)),1):
            for name,suffix,offset in (("bolt","",-13.6),("sleeve","-1",-9.3),
                    ("sleeve","-2",9.3),("washer","-1",-13.1),
                    ("washer","-2",13.1),("nut","",16.1)):
                shapes[f"{name.capitalize()} {side}{i}{suffix}"]=parts[name].translate((x,y+offset,z))
    return shapes
