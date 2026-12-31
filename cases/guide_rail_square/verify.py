"""Original guide square geometry and distinct Dovetail API candidates.

---
rules: [DOVETAIL-01, DOVETAIL-02, DOVETAIL-03, PARAMETER-01, PATTERN-07, CHAMFER-01]
"""
import ast
from pathlib import Path
from math import floor,radians,sin,cos,tan,hypot

from cases.spec import Case,Edit,Part

SOURCE="https://github.com/brainboxemb/catalog.cad.cbpf/tree/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/subassemblies/guide_rail_square/"

# Independently reconstructed intermediate edit states. Original grouped
# checkpoints retain the catalog values; tiny reference miter differences
# stay within the original 0.05 mm³ limit.
VOLUMES={
    ("original","base"):(152765.84421906146,171501.4809482269,174966.26692962708,
                         174951.1051248873,175824.90650147208,174933.90650147188,
                         174836.57310938014),
    ("api","base"):(152371.1680881663,171057.4703034657,174522.25628486642,
                    174507.09448015105,175380.89585671088,174489.8958567103,
                    174236.72033912418),
    ("original","jaw"):(88063.35294028967,99088.1664757748,102522.72476315493,
                        102559.74513215047),
    ("api","jaw"):(88145.60580250152,99181.63878151978,102616.19706890026,102653.20811464496),
}
STATES=({},{"width":90},{"width":90,"jaw_width":90},
        {"width":90,"jaw_width":90,"spacing":40},
        {"width":90,"jaw_width":90,"spacing":40,"offset":51.063},
        {"width":90,"jaw_width":90,"spacing":40,"offset":51.063,"slot":7.928},
        {"width":90,"jaw_width":90,"spacing":40,"offset":51.063,"slot":7.928,"clearance":0.4})


def expected(kind,mode,index=0):
    """Check guides, rib crests, continuous web, locator and both key lead-ins."""
    state=STATES[index]
    width,jaw_width,spacing=state.get("width",80),state.get("jaw_width",86),state.get("spacing",38)
    offset,slot=state.get("offset",50.063),state.get("slot",8.428)
    ready=0.25-3*sin(radians(3))
    left=ready-jaw_width
    ll=offset+0.25
    ln=ll+2.156
    lr=ll+1.906+slot-0.428
    right=lr+39.781
    center=0.25-jaw_width/2-3.25
    stations=(center-spacing/2,center+spacing/2)
    y=-width/2
    first=y-floor((width-20)/10)*5
    p=[]
    for x in stations:
        if kind=="base":
            p.extend([((x,y,-2),False),((x+7.5,y,-0.3),True),
                      ((x+7.5,y,-4),False),((x+9.5,y,-4),True),((x,y,-5.8),True)])
        else:
            xe=x+tan(radians(3))*(-3.3-y)
            p.extend([((x,y,-3),True),((x+7.3,y,-4.5),True),((x+9.3,y,-3),False),
                      ((x,y,-5.1),False),((xe,-3.3,-4.5),False),((xe,-3.3,-3),True),
                      ((xe,-2.8,-2),False)])
    if kind=="base":
        x=(lr+4.781+right-4)/2
        p.extend([((x,first,-11),False),((x,first+5,-11),True),((x,first,-6),True),
                  (((ln+lr)/2,y,1),True),((ll+0.5,y,1),False),((ll+0.5,y,7),True),
                  ((left+0.1,y,-8),True),((left-0.1,y,-8),False)])
        bounds=((left,-width,-12),(right,0,7.8))
    else:
        x=(left+4+stations[0]-10)/2
        p.extend([((x,first,1),False),((x,first+5,1),True),((x,first,6),True),
                  ((ready-2,y,10),True),((ready+0.1,y,10),False),((ready-2,y,12.3),False)])
        bounds=((left,-width,-5),(ready,0,12.25))
    return VOLUMES[mode,kind][index],bounds,tuple(p)


def assembly(mode,travel):
    """Ready, Closed and Open placements of the two printable solids."""
    bv,bb,_=expected("base",mode)
    jv,jb,_=expected("jaw",mode)
    shift=(-travel*sin(radians(3)),-travel*cos(radians(3)),0)
    jb=tuple(tuple(a+b for a,b in zip(row,shift,strict=True)) for row in jb)
    parts=(Part("Square Base",bv,bb),Part("Sliding Jaw",jv,jb))
    bounds=(tuple(min(p.bounds[0][i] for p in parts) for i in range(3)),
            tuple(max(p.bounds[1][i] for p in parts) for i in range(3)))
    probes=(((80,-40,-5),True),((60,-40,6),True),((-50,-40,10),True),
            ((120,-40,0),False),((-50,-40,13),False))
    return bv+jv,bounds,probes,parts


def cases():
    """Test full models, native edits and assembly travel without changing the catalog."""
    changes=(("width_mm",90,80),("jaw_width_mm",90,86),("guide_spacing_mm",40,38),
             ("rail_channel_offset_mm",51.063,50.063),("rail_slot_width_mm",7.928,8.428),
             ("dovetail_clearance_mm",0.4,0.35))
    for mode in ("original","api"):
        for kind in ("base","jaw"):
            sequence=changes if kind=="base" else changes[:3]
            edits=[]
            for i,(name,value,nominal) in enumerate(sequence,1):
                edits.append(Edit(name,f"{value} mm",*expected(kind,mode,i),tolerance=0.05))
            for i in reversed(range(len(sequence))):
                name,_,nominal=sequence[i]
                edits.append(Edit(name,f"{nominal} mm",*expected(kind,mode,i),tolerance=0.05))
            yield Case(f"guide_rail_square/{kind}-{mode}",
                       "Full ribbed square part, angled original or API dovetail.",
                       *expected(kind,mode),solids=1,tolerance=0.05,origin=SOURCE,edits=tuple(edits))
        volume,bounds,probes,parts=assembly(mode,0)
        edits=[]
        for travel in (-3,20,0):
            v,b,p,placed=assembly(mode,travel)
            edits.append(Edit("slide_travel_mm",f"{travel} mm",v,b,p,
                              solids=2,tolerance=0.05,parts=placed))
        yield Case(f"guide_rail_square/printed-assembly-{mode}",
                   "Two printed solids at Ready, Closed and Open; no reference rail.",
                   volume,bounds,probes,solids=2,tolerance=0.05,origin=SOURCE,
                   parts=parts,edits=tuple(edits))

    # Separate nominal controls for #77. Keep the original linked-angle
    # cases above unchanged; these cannot resize the rib geometry natively.
    for mode in ("original","api"):
        for kind in ("base","jaw"):
            volume,bounds,probes=expected(kind,mode)
            edits=()
            if kind=="base":
                changed=152679.32564614914 if mode=="original" else 152146.12318364534
                edits=(Edit("dovetail_clearance_mm","0.4 mm",changed,bounds,probes,tolerance=0.05),
                       Edit("dovetail_clearance_mm","0.35 mm",volume,bounds,probes,tolerance=0.05))
            yield Case(f"guide_rail_square/{kind}-{mode}-fixed",
                       "Full nominal geometry with fixed plate dimensions, separate from linked-angle test.",
                       volume,bounds,probes,solids=1,tolerance=0.05,origin=SOURCE,edits=edits)
        volume,bounds,probes,parts=assembly(mode,0)
        edits=[]
        for travel in (-3,20,0):
            v,b,p,placed=assembly(mode,travel)
            edits.append(Edit("slide_travel_mm",f"{travel} mm",v,b,p,
                              solids=2,tolerance=0.05,parts=placed))
        yield Case(f"guide_rail_square/printed-assembly-{mode}-fixed",
                   "Complete printed pair with fixed plate dimensions and editable travel.",
                   volume,bounds,probes,solids=2,tolerance=0.05,origin=SOURCE,
                   parts=parts,edits=tuple(edits))


    for mode in ("original","api"):
        volume,bounds,probes,parts=full_assembly(mode,0)
        edits=[]
        for travel in (-3,20,0):
            v,b,p,placed=full_assembly(mode,travel)
            edits.append(Edit("slide_travel_mm",f"{travel} mm",v,b,p,
                              solids=3,tolerance=0.05,parts=placed))
        yield Case(f"guide_rail_square/full-assembly-{mode}-fixed",
                   "Complete printed square and original measured guide rail, at three travel positions.",
                   volume,bounds,probes,solids=3,tolerance=0.05,origin=SOURCE,
                   parts=parts,edits=tuple(edits))


def rail_points():
    """Read the independent, unchanged historical section, not the CBF model."""
    path=Path(__file__).with_name("reference")/"historical_festool.py"
    tree=ast.parse(path.read_text(encoding="utf-8"))
    (literal,)= [node.value for node in tree.body if isinstance(node,ast.Assign)
                 and any(isinstance(t,ast.Name) and t.id=="POINTS" for t in node.targets)]
    points=list(ast.literal_eval(literal))
    area=sum(x*v-u*y for (x,y),(u,v) in zip(points,points[1:]+points[:1],strict=True))/2
    assert len(points)==59 and abs(area-446.7737)<1e-8
    return points


def rail_probes():
    """Check both sides of each measured section edge outside the printed parts."""
    points=rail_points()
    probes=[]
    for (x,z),(u,v) in zip(points,points[1:]+points[:1],strict=True):
        length=hypot(u-x,v-z)
        nx,nz=-(v-z)/length,(u-x)/length
        for sign,wanted in ((1,True),(-1,False)):
            probes.append(((0.25+(x+u)/2+sign*0.025*nx,100,
                            (z+v)/2+sign*0.025*nz),wanted))
    return tuple(probes)


def full_assembly(mode,travel):
    """Retain the original third body and verify its world-space rail section."""
    volume,bounds,probes,parts=assembly(mode,travel)
    rail=Part("Reference Guide Rail",134032.11,((0.25,-80,0),(184.45,220,10.5)))
    parts=(*parts,rail)
    bounds=(tuple(min(p.bounds[0][i] for p in parts) for i in range(3)),
            tuple(max(p.bounds[1][i] for p in parts) for i in range(3)))
    return volume+rail.volume,bounds,probes+rail_probes(),parts
