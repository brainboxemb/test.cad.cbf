"""Reproduce the complete guide square reference and all declared edit states."""
import argparse
import json
from math import cos,radians,sin
from pathlib import Path

import cadquery as cq

from cases.guide_rail_square import verify
from cases.guide_rail_square.reference.square_reference import base,jaw


def measure(shape,target,label):
    """Measure valid single solids, bounds and independent material points."""
    volume,bounds,probes=target
    actual=shape.Volume(tol=1e-10)
    box=shape.BoundingBox()
    limits=((box.xmin,box.ymin,box.zmin),(box.xmax,box.ymax,box.zmax))
    bad=[(p,w) for p,w in probes if shape.isInside(cq.Vector(*p),1e-7)!=w]
    errors=[]
    if not shape.isValid() or len(shape.Solids())!=1:
        errors.append("Invalid reference solid")
    if abs(actual-volume)>0.05:
        errors.append("Volume mismatch")
    if any(abs(a-b)>0.01 for row,wanted in zip(limits,bounds,strict=True)
           for a,b in zip(row,wanted,strict=True)):
        errors.append("Bounds mismatch")
    if bad:
        errors.append("Material probe mismatch")
    return {"state":label,"volume_mm3":actual,"expected_volume_mm3":volume,
            "bounds":limits,"wrong_probes":bad,"errors":errors}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path,default=Path("build/reference/guide_rail_square"))
    args=parser.parse_args()
    args.output.mkdir(parents=True,exist_ok=True)
    rows=[]
    rail=(cq.Workplane("XZ",origin=(0.25,220,0)).polyline(verify.rail_points())
          .close().extrude(300).val())
    rows.append(measure(rail,(134032.11,((0.25,-80,0),(184.45,220,10.5)),
                              verify.rail_probes()),"Reference Guide Rail"))
    cq.exporters.export(rail,str(args.output/"reference-rail.step"))
    for mode in ("original","api"):
        nominal={}
        for kind,builder,count in (("base",base,7),("jaw",jaw,4)):
            for i in range(count):
                label=f"{mode}-{kind}-{i}"
                shape=builder(mode,**verify.STATES[i])
                rows.append(measure(shape,verify.expected(kind,mode,i),label))
                if i==0:
                    nominal[kind]=shape
                    cq.exporters.export(shape,str(args.output/(label+".step")))
        volume,bounds,probes=verify.expected("base",mode)
        changed=152679.32564614914 if mode=="original" else 152146.12318364534
        rows.append(measure(base(mode,clearance=0.4),(changed,bounds,probes),
                            f"{mode}-base-fixed-clearance-0.4"))
        for travel in (-3,0,20):
            shift=(-travel*sin(radians(3)),-travel*cos(radians(3)),0)
            shifted=nominal["jaw"].translate(shift)
            parts=verify.assembly(mode,travel)[-1]
            rows.append(measure(shifted,(parts[1].volume,parts[1].bounds,()),
                                f"{mode}-{travel}-placement"))
            overlap=nominal["base"].intersect(shifted).Volume(tol=1e-10)
            rows.append({"state":f"{mode}-{travel}-interference","volume_mm3":overlap,
                         "errors":["Assembly interference"] if overlap>1e-7 else []})
            for name,printed in (("base",nominal["base"]),("jaw",shifted)):
                intersection=rail.intersect(printed).Volume(tol=1e-10)
                rows.append({"state":f"{mode}-{travel}-rail-{name}",
                             "volume_mm3":intersection,
                             "errors":["Rail interference"] if intersection>1e-7 else []})
    (args.output/"results.json").write_text(json.dumps(rows,indent=2)+"\n")
    for row in rows:
        print(row["state"],"FAIL" if row["errors"] else "PASS",row["errors"])
    return int(any(row["errors"] for row in rows))


if __name__=="__main__":
    raise SystemExit(main())
