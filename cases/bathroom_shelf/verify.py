"""Original bathroom shelf printed geometry and separate Dovetail API candidates.

---
rules: [DOVETAIL-01, DOVETAIL-02, DOVETAIL-03, DOVETAIL-04, PATTERN-07, PARAMETER-01]
"""
from math import pi, sqrt
from cases.spec import Case, Edit, Part

SOURCE = "https://github.com/brainboxemb/catalog.cad.cbpf/tree/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/subassemblies/bathroom_gap_shelf/"

# Independent CadQuery volumes; original nominal values agree with catalog YAML.
# Order: nominal, gap=145, spacing=136, board=8, clearance=0.4 (where applicable).
VOLUMES = {
    ("original","tray"): (232926.61021791,240335.710217915,232926.610217915,266785.150034254,232422.890217915),
    ("api","tray"): (232775.825765511,240179.058666196,232775.825765511,266634.365581851,232235.315935351),
    ("original","support"): (104208.89154204,107961.346760385),
    ("api","support"): (104220.746055986,107973.687115045),
    ("original","housing"): (56332.33970760,59392.339707611),
    ("api","housing"): (56339.016366751,59399.016366751),
    ("original","cover"): (48255.07645349,51315.076453494,None,None,48156.242046938),
    ("api","cover"): (48237.975200924,51297.975200924,None,None,48136.632612716),
}


def expected(kind,mode,index=0):
    """Check all six cut windows, guide features, stops and pad seats."""
    gap = 145 if index==1 else 140
    spacing = 136 if index==2 else 130
    clearance = 0.4 if index==4 else 0.3
    board = 8 if index==3 else 7
    p = []
    if kind=="tray":
        for y in (-spacing/2,spacing/2):
            p.extend([((10,y,1),False),((10,y+4,1),False),((10,y+5.9,0.5),True),
                      ((10,y+5.8,3),False),((10,y,3.55 if clearance<0.4 else 3.65),True),
                      ((gap-10.7,y,2),False),((gap-10.3,y,2),True),((2,y,1),False)])
        for y in (-80,0,80):
            p.extend([((gap+5,y,0.5),False),((gap+5,y,1.1),True)])
        p += [((80,109,board+1),True),((80,100,board+1),False),
              ((80,0,board-0.1),True),((0.5,0,1),False)]
        bounds = ((1,-110,0),(gap+15,110,board+3))
    elif kind=="support":
        for x,z in [(gap-54,-106),(gap-46.5,-76)]:
            p.extend([((x,0,z),False),((x+3,0,z),True)])
        for x,z in [(gap-22,-92),(gap-22,-60),(gap-22,-28),
                    (gap-54,-60),(gap-54,-28),(gap-86,-28)]:
            p.append(((x,0,z),False))
        for z in (-96,-60,-24):
            p.extend([((gap-0.5,0,z),False),((gap-1.1,0,z),True)])
        p += [((20,0,2.8),True),((20,5.5,2.8),True),((20,5.8,0.2),False),
              ((11.8,0,1),False),((gap-5.8,0,1),False),
              ((gap-20,0,-0.2),True),((20,0,3.2),False)]
        bounds = ((9.789016307 if gap==145 else 9.65966337,-6,-120),(gap,6,3.1))
    else:
        for x,z in [(gap-56,-106),(gap-38.5,-36)]:
            p.append(((x,0,z),False))
        for x in (24,56):
            for z in (-100,-68,-36):
                p.append(((x,0,z),False))
        p += [((12,0,-70),True),((7.5,4,-70),kind=="housing")]
        if kind=="housing":
            for z in (-97,-65,-33):
                p.extend([((8.5,17,z),True),((10.8,17,z),False)])
            for z in (-82,-50,-18):
                p.append(((8.5,17,z),False))
            for z in (-100,-68,-36):
                p.extend([((5.5,6.3,z),False),((6.1,6.3,z),True)])
        else:
            p += [((8.5,-1.5,-80),False),((11.2,-1.5,-80),True),
                  ((8.5,-2,-108.4),True),((8.5,-2,-108.2),False),((8.5,1,-80),True)]
        bounds = ((5,-3,-118),(gap-24,18.6 if kind=="housing" else 3,-16))
    return VOLUMES[(mode,kind)][index],bounds,tuple(p)


def assembly(mode,travel):
    """Seven printed parts at the original 0/20/40 mm guide travel."""
    parts=[]
    def add(name,kind,shift):
        volume,bounds,_=expected(kind,mode)
        parts.append(Part(name,volume,tuple(tuple(a+b for a,b in zip(row,shift,strict=True))
                                            for row in bounds)))
    for side,y in (("L",-65),("R",65)):
        add("Support "+side,"support",(0,y,0))
        add("Housing "+side,"housing",(2-travel/4,y-9.3,-travel))
        add("Cover "+side,"cover",(2-travel/4,y+9.3,-travel))
    add("Tray","tray",(5,0,0))
    bounds = (tuple(min(p.bounds[0][i] for p in parts) for i in range(3)),
              tuple(max(p.bounds[1][i] for p in parts) for i in range(3)))
    probes = (((80,0,5),True),((80,0,9),False),((-10,0,-30),False),
              ((120,-65,-5),True),((120,65,-5),True))
    return sum(p.volume for p in parts),bounds,probes,tuple(parts)


def cases():
    """Keep the original design and the changed-fit API experiment separate."""
    for mode in ("original","api"):
        for kind in ("tray","support","housing","cover"):
            changes=[("gap_mm",145,140,1)]
            if kind=="tray":
                changes.extend([("bracket_spacing_mm",136,130,2),("board_thickness_mm",8,7,3)])
            if kind in ("tray","cover"):
                changes.append(("dovetail_clearance_mm",0.4,0.3,4))
            edits=[]
            for name,value,nominal,index in changes:
                edits.extend([Edit(name,f"{value} mm",*expected(kind,mode,index),tolerance=0.1),
                              Edit(name,f"{nominal} mm",*expected(kind,mode),tolerance=0.1)])
            yield Case(f"bathroom_shelf/{kind}-{mode}",
                       "Complete printed part with original or normal-offset dovetail section.",
                       *expected(kind,mode),solids=1,tolerance=0.1,origin=SOURCE,edits=tuple(edits))
        volume,bounds,probes,parts=assembly(mode,20)
        edits=[]
        for travel in (0,40,20):
            v,b,p,placed=assembly(mode,travel)
            edits.append(Edit("travel_mm",f"{travel} mm",v,b,p,solids=7,
                              tolerance=0.1,parts=placed))
        yield Case(f"bathroom_shelf/printed-assembly-{mode}",
                   "Seven printed parts, linked copies and original travel states, no guide hardware.",
                   volume,bounds,probes,solids=7,tolerance=0.1,origin=SOURCE,
                   parts=parts,edits=tuple(edits))

    for kind in ("bolt","sleeve","washer","nut"):
        edits=()
        if kind=="sleeve":
            edits=tuple(Edit("sleeve_length_mm",f"{length} mm",*hardware(kind,length),tolerance=0.1)
                        for length in (7,6.6))
        yield Case("bathroom_shelf/guide-"+kind,"Original guide hardware envelope.",
                   *hardware(kind),solids=1,tolerance=0.1,origin=SOURCE,edits=edits)
    for mode in ("original","api"):
        volume,bounds,probes,parts=full_assembly(mode,20)
        edits=[]
        for travel in (0,40,20):
            v,b,p,placed=full_assembly(mode,travel)
            edits.append(Edit("travel_mm",f"{travel} mm",v,b,p,solids=31,
                              tolerance=0.1,parts=placed))
        yield Case(f"bathroom_shelf/full-assembly-{mode}",
                   "Full 31-solid shelf with fixed guide hardware and adjustable housing.",
                   volume,bounds,probes,solids=31,tolerance=0.1,origin=SOURCE,
                   parts=parts,edits=tuple(edits))


def hardware(kind,length=6.6):
    """Analytic thread-free fastener and sleeve geometry, independent of CAD."""
    if kind=="bolt":
        volume=pi*3.5**2*4+pi*2**2*35-2.5*sqrt(3)*3**2/2
        bounds=((-3.5,-4,-3.5),(3.5,35,3.5))
        probes=(((0,-3,0),False),((0,-1.4,0),True),((2.5,-3,0),True),
                ((0,34,0),True),((2.1,34,0),False),((0,35.1,0),False))
    elif kind in ("sleeve","washer"):
        radius=4 if kind=="sleeve" else 6
        length=length if kind=="sleeve" else 1
        volume=pi*(radius**2-2.15**2)*length
        bounds=((-radius,-length/2,-radius),(radius,length/2,radius))
        probes=(((0,0,0),False),((2.1,0,0),False),((2.2,0,0),True),
                ((radius-0.1,0,0),True),((radius+0.1,0,0),False),
                ((3,length/2-0.1,0),True),((3,length/2+0.1,0),False))
    else:
        radius=7/sqrt(3)
        volume=(sqrt(3)*7**2/2-pi*2.15**2)*5
        bounds=((-radius,-2.5,-3.5),(radius,2.5,3.5))
        probes=(((0,0,0),False),((2.2,0,0),True),((3.9,0,0),True),
                ((0,0,3.4),True),((0,0,3.6),False),((3,2.6,0),False))
    return volume,bounds,probes


def full_assembly(mode,travel):
    """Original 31 placements: seven printed parts and four guide stacks."""
    _,_,probes,printed=assembly(mode,travel)
    parts=list(printed)
    for side,y in (("L",-65),("R",65)):
        for i,(x,z) in enumerate(((86,-106),(93.5,-76)),1):
            label=f"{side}{i}"
            for kind,suffix,offset in (("bolt","",-13.6),
                    ("sleeve","-1",-9.3),("sleeve","-2",9.3),
                    ("washer","-1",-13.1),("washer","-2",13.1),
                    ("nut","",16.1)):
                volume,bounds,_=hardware(kind)
                shift=(x,y+offset,z)
                parts.append(Part(kind.capitalize()+" "+label+suffix,volume,
                                  tuple(tuple(a+b for a,b in zip(row,shift,strict=True))
                                        for row in bounds)))
    bounds=(tuple(min(p.bounds[0][i] for p in parts) for i in range(3)),
            tuple(max(p.bounds[1][i] for p in parts) for i in range(3)))
    return sum(p.volume for p in parts),bounds,probes,tuple(parts)
