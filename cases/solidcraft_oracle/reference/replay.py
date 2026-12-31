"""Independent CadQuery reconstruction and analytic checks for upstream cases."""
import argparse
from pathlib import Path
import json

import cadquery as cq

from cases.solidcraft_oracle import verify

V=cq.Vector


def coaxial(offset):
    """Fuse the two original coaxial cylinders."""
    return cq.Solid.makeCylinder(10,30).fuse(
        cq.Solid.makeCylinder(10,30,V(0,0,offset))).clean()


def overlapping(ring_radius):
    """Apply individual hole cuts in the prescribed order."""
    body=cq.Solid.makeBox(100,100,5,V(-50,-50,0))
    for x,y in verify.centers(ring_radius):
        body=body.cut(cq.Solid.makeCylinder(5,7,V(x,y,-1))).clean()
    return body


def rounded_octagon(radius):
    """Bevel all four vertical edges then round all eight top edges."""
    box=cq.Workplane("XY").box(40,30,20,centered=False)
    return box.edges("|Z").chamfer(5).faces(">Z").edges().fillet(radius).val()


def lid(height):
    """Rebuild the rounded plate, skirt and all four original rib joins."""
    def box(x,y,z,a,b,c):
        return cq.Solid.makeBox(a,b,c,V(x,y,z))
    body=(cq.Workplane("XY").box(76.8,89.3,2.4,centered=False)
          .edges("|Z").fillet(3).val().translate((100,0,0)))
    skirt=box(102.65,2.65,2.4,71.5,84,3).cut(box(104.15,4.15,2.4,68.5,81,3))
    body=body.fuse(skirt).clean()
    for dims in ((104.4,5.4,-1,68,61,8),(116.4,72,-1,44,10,8),
                 (127.4,84,2.4,22,6,4)):
        body=body.cut(box(*dims)).clean()
    for x in (102.8,172.4):
        for y in (14,48):
            body=body.fuse(box(x,y,2.4,1.6,6,height)).clean()
    return body


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path,default=Path("build/reference/solidcraft_oracle"))
    args=parser.parse_args()
    args.output.mkdir(parents=True,exist_ok=True)
    rows=[]
    for builder,oracle,values in ((coaxial,verify.coaxial,(20,15)),
            (overlapping,verify.overlapping,(25,26)),
            (rounded_octagon,verify.rounded_octagon,(2,1)),
            (lid,verify.lid,(11.7,13))):
        for value in values:
            shape=builder(value)
            volume,bounds,probes=oracle(value)
            actual=shape.Volume(tol=1e-10)
            box=shape.BoundingBox()
            limits=((box.xmin,box.ymin,box.zmin),(box.xmax,box.ymax,box.zmax))
            wrong=[(p,w) for p,w in probes if shape.isInside(V(*p),1e-7)!=w]
            errors=[]
            if not shape.isValid() or len(shape.Solids())!=1:
                errors.append("Invalid reference solid")
            if abs(actual-volume)>0.05:
                errors.append("Volume mismatch")
            if any(abs(a-b)>1e-4 for row,wanted in zip(limits,bounds,strict=True)
                   for a,b in zip(row,wanted,strict=True)):
                errors.append("Bounds mismatch")
            if wrong:
                errors.append("Material probe mismatch")
            label=f"{builder.__name__}-{value}"
            rows.append({"state":label,"volume_mm3":actual,"expected_volume_mm3":volume,
                         "probe_count":len(probes),"wrong_probes":wrong,"errors":errors})
            cq.exporters.export(shape,str(args.output/(label+".step")))
            print(label,actual,errors,flush=True)
    (args.output/"results.json").write_text(json.dumps(rows,indent=2)+"\n")
    return int(any(row["errors"] for row in rows))


if __name__=="__main__":
    raise SystemExit(main())
