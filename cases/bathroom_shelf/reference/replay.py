"""Recalculate the shelf states and assembly interference without CBF."""
import argparse
import json
from itertools import combinations
from pathlib import Path

import cadquery as cq

from cases.bathroom_shelf import verify
from cases.bathroom_shelf.reference.shelf_reference import tray,support,cheek,placed
from cases.bathroom_shelf.reference.hardware_reference import hardware,complete


def measure(shape,target,label):
    """Check independent volumes, bounds and local material against stored targets."""
    v,b,p=target
    box=shape.BoundingBox()
    bounds=((box.xmin,box.ymin,box.zmin),(box.xmax,box.ymax,box.zmax))
    volume=shape.Volume(tol=1e-10)
    bad=[(point,want) for point,want in p if shape.isInside(cq.Vector(*point),1e-7)!=want]
    errors=[]
    if not shape.isValid() or len(shape.Solids())!=1:
        errors.append("Invalid independent solid")
    if abs(volume-v)>0.1:
        errors.append("Volume mismatch")
    if any(abs(a-b)>0.01 for row,wanted in zip(bounds,b,strict=True)
           for a,b in zip(row,wanted,strict=True)):
        errors.append("Bounds mismatch")
    if bad:
        errors.append("Material probe mismatch")
    return {"state":label,"volume_mm3":volume,"expected_volume_mm3":v,
            "bounds":bounds,"wrong_probes":bad,"probe_count":len(p),"errors":errors}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path,default=Path("build/reference/bathroom_shelf"))
    parser.add_argument('--include-hardware',action='store_true',help='Also check all hardware and complete 31-solid assemblies')
    args=parser.parse_args()
    args.output.mkdir(parents=True,exist_ok=True)
    rows=[]
    if args.include_hardware:
        for kind in ("bolt","sleeve","washer","nut"):
            rows.append(measure(hardware(kind),verify.hardware(kind),f"guide-{kind}"))
        rows.append(measure(hardware("sleeve",7),verify.hardware("sleeve",7),"guide-sleeve-7"))
    for mode in ("original","api"):
        for kind,builder,suffix in (("tray",tray,"groove"),("support",support,"rail"),
                                    ("housing",cheek,"key"),("cover",cheek,"slot")):
            for index,options in enumerate(({},{"gap":145},{"spacing":136},
                                            {"board_thickness":8},{"clearance":0.4})):
                if index>=len(verify.VOLUMES[mode,kind]) or verify.VOLUMES[mode,kind][index] is None:
                    continue
                shape=builder(mode+"-"+suffix,**options)
                label=f"{mode}-{kind}-{index}"
                rows.append(measure(shape,verify.expected(kind,mode,index),label))
                if index==0:
                    cq.exporters.export(shape,str(args.output/(label+".step")))
        for travel in (0,20,40):
            shapes=complete(mode,travel) if args.include_hardware else placed(mode,travel)
            expected=(verify.full_assembly(mode,travel) if args.include_hardware
                      else verify.assembly(mode,travel))[-1]
            for part in expected:
                rows.append(measure(shapes[part.name],(part.volume,part.bounds,()),
                                    f"{mode}-{travel}-{part.name}"))
            overlaps=[]
            for (name,a),(other,b) in combinations(shapes.items(),2):
                ba,bb=a.BoundingBox(),b.BoundingBox()
                if any(min(u,v)<=max(s,t)+1e-8 for u,v,s,t in zip(
                    (ba.xmax,ba.ymax,ba.zmax),(bb.xmax,bb.ymax,bb.zmax),
                    (ba.xmin,ba.ymin,ba.zmin),(bb.xmin,bb.ymin,bb.zmin),strict=True)):
                    continue
                volume=a.intersect(b).Volume(tol=1e-10)
                if volume>1e-7:
                    overlaps.append((name,other,volume))
            rows.append({"state":f"{mode}-{travel}-interference","overlaps":overlaps,
                         "errors":["Assembly interference"] if overlaps else []})
    (args.output/"results.json").write_text(json.dumps(rows,indent=2)+"\n")
    for row in rows:
        print(row["state"],"FAIL" if row["errors"] else "PASS",row["errors"])
    return int(any(row["errors"] for row in rows))


if __name__=="__main__":
    raise SystemExit(main())
