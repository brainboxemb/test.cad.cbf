"""Original MFT corner insert and open-frame supports.

---
rules: [OUTLINE-02, FILLET-01, CHAMFER-01, EDGE-04, PATTERN-07, PARAMETER-01]
"""
from math import pi, sqrt
from cases.spec import Case, Edit

SOURCE = "https://github.com/brainboxemb/catalog.cad.cbpf/tree/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/assemblies/simple_mft_assembly/"
INSERT_VOLUME = 6544.030830062914


def insert(radius=0.8, length=10, notch=1.2):
    """Independent root-round and diagonal-notch volume changes."""
    volume = INSERT_VOLUME + 2*17.5*(1-pi/4)*(radius**2-0.8**2)
    volume -= 26.6*(2*notch*length+pi*notch**2/2-2*1.2*10-pi*1.2**2/2)
    probes = [((-12,-12,13),True),((-13,-13,13),False),
              ((-4,-4,13),False),((-2,-5,13),True),
              ((-9.3338095,-9.3338095,13),not length>=10),
              ((-2,-15,2),True),((2,-14,2),False),
              ((2,-14,13),True),((2,-14,24),False),
              ((2,-17.5,13),True),((2,-17.5,5),False),
              ((5,-16.25,13),False),((5,-14,13),True)]
    # Only use a stable point within the straight notch; the moving end is
    # tested at independently calculated offsets from its circular cap.
    probes = [row for row in probes if row[0]!=(-9.3338095,-9.3338095,13)]
    u = (3.2+length)/sqrt(2)
    for offset,wanted in ((notch-0.1,False),(notch+0.1,True)):
        probes.append(((-u-offset/sqrt(2),-u-offset/sqrt(2),13),wanted))
    # Material added by each concave root round is between the old walls.
    probes.append(((0.1,-13.2,13),radius>0.4))
    probes.append(((0.65,-12.65,13),False))
    probes += [((y,x,z),wanted) for (x,y,z),wanted in list(probes) if x!=y]
    return volume,((-18.25,-18.25,0),(5.5,5.5,26.6)),tuple(probes)


def removed(radius, depth, bevels):
    """Cylinder and the extra volume of its 45-degree entry bevels."""
    c = 0.4
    return pi*radius**2*depth + bevels*pi*(radius*c*c+c**3/3)


def bracket(kind, rear=False, rail=8.5, driver=18, screw=8.5, seat=5):
    """Use original independent nominal volume and analytic bore-only changes."""
    corner = kind=="corner"
    count = 4 if corner else 2
    base = 106440.77072947191 if corner else 94152.32520618026
    volume = base-count*(removed(rail/2,5,2)-removed(4.25,5,2))
    volume -= removed(driver/2,33-seat,1)+removed(screw/2,seat,1)
    volume += removed(9,28,1)+removed(4.25,5,1)
    x = 34 if corner else 90 if rear else 35
    y = 118
    probes = [((x,y,1),False),((x,y,30),False),
              ((x+6,y,10),False),((x+6,y,31),True),
              ((x+10,y,10),True),((x+4,y,31),False),
              ((x+6,y,33-seat-0.1),False),((x+6,y,33-seat+0.1),True),
              ((12.5,-8,3),True),((12.5,-8,8),False),
              ((12.5,2.5,8),True),((12.5,2.5,19.5),False)]
    for station in (12.5,62.5 if corner else 112.5):
        probes += [((station,2.5,19.5),False),
                   ((station,2.5,19.5+rail/2+0.1),True),
                   ((station,0.1,19.5+rail/2+0.2),False),
                   ((station,2.5,19.5+rail/2+0.2),True)]
        if corner:
            probes += [((2.5,station,19.5),False),
                       ((2.5,station,19.5+rail/2+0.1),True)]
    if corner:
        probes += [((20,40,15),False),((0.5,80,15),True),
                   ((10,125,15),False),((-10,-10,3),True),((-16,-16,3),False)]
        bounds = ((-18,-18,0),(75,145,33))
        if rear:
            probes = [((y,x,z),wanted) for (x,y,z),wanted in probes]
            bounds = ((-18,-18,0),(145,75,33))
    else:
        probes += [((62.5,20,15),False),((62.5,2.5,15),True)]
        bounds = ((0,-18,0),(125,133,33))
    return volume,bounds,tuple(probes)


def cases():
    """Retain the original parts and a sharp insert diagnostic."""
    for name in ("insert","insert-mirrored","insert-sharp"):
        sharp = name=="insert-sharp"
        r = 0 if sharp else 0.8
        edits = [Edit("notch_length_mm","11 mm",*insert(r,length=11),tolerance=0.05),
                 Edit("notch_length_mm","10 mm",*insert(r),tolerance=0.05),
                 Edit("notch_radius_mm","1.3 mm",*insert(r,notch=1.3),tolerance=0.05),
                 Edit("notch_radius_mm","1.2 mm",*insert(r),tolerance=0.05)]
        if not sharp:
            edits += [Edit("lip_root_fillet_mm","0.6 mm",*insert(0.6),tolerance=0.05),
                      Edit("lip_root_fillet_mm","0.8 mm",*insert(),tolerance=0.05)]
        yield Case("mft_rail/"+name,"Original insert outline, clip pairs and selective lip-root rounds.",
                   *insert(r),solids=1,tolerance=0.05,origin=SOURCE,edits=tuple(edits))
    for kind in ("corner","support"):
        for rear in (False,True):
            edits = []
            for name,key,value,nominal in (
                ("rail_bolt_diameter_mm","rail",9,8.5),
                ("screwdriver_clearance_diameter_mm","driver",19,18),
                ("mft_screw_diameter_mm","screw",9,8.5),
                ("screw_seat_thickness_mm","seat",4.5,5),
            ):
                edits.extend((Edit(name,f"{value} mm",*bracket(kind,rear,**{key:value}),tolerance=0.05),
                              Edit(name,f"{nominal} mm",*bracket(kind,rear),tolerance=0.05)))
            yield Case(f"mft_rail/{kind}-{'rear' if rear else 'front'}",
                       "Original complete open-frame M8 rail support with both entry bevels.",
                       *bracket(kind,rear),solids=1,tolerance=0.05,origin=SOURCE,edits=tuple(edits),
                       feature_steps=(1,1) if kind=="corner" else (1,))
