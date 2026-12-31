"""Reproduce the independent volumes, bounds and material probes.

Run from repository root with CadQuery 2.8.0:
python -m cases.mft_rail.reference.replay
"""
import argparse
import json
from pathlib import Path
import cadquery as cq

from cases.mft_rail import verify
from cases.mft_rail.reference.insert_reference import insert
from cases.mft_rail.reference.m8_corner_reference import corner
from cases.mft_rail.reference.finished_support_reference import support


def check(shape, expected, label):
    """Compare independent geometry against the checked-in analytic target."""
    volume,bounds,probes=expected
    box=shape.BoundingBox()
    actual_bounds=((box.xmin,box.ymin,box.zmin),(box.xmax,box.ymax,box.zmax))
    actual_volume=shape.Volume(tol=1e-10)
    bad=[{"point":p,"expected":wanted} for p,wanted in probes
         if shape.isInside(cq.Vector(*p),tolerance=1e-7)!=wanted]
    errors=[]
    if not shape.isValid() or len(shape.Solids())!=1:
        errors.append("Invalid reference solid")
    if abs(actual_volume-volume)>0.05:
        errors.append("Volume mismatch")
    if any(abs(a-b)>1e-4 for row,wanted in zip(actual_bounds,bounds,strict=True)
           for a,b in zip(row,wanted,strict=True)):
        errors.append("Bounds mismatch")
    if bad:
        errors.append("Material probe mismatch")
    return {"state":label,"volume_mm3":actual_volume,"expected_volume_mm3":volume,
            "bounds":actual_bounds,"expected_bounds":bounds,
            "probes_checked":len(probes),"wrong_probes":bad,"errors":errors}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path,default=Path("build/reference/mft_rail/results.json"))
    args=parser.parse_args()
    rows=[]
    for radius in (0.8,0,0.6):
        for length,notch in ((10,1.2),(11,1.2),(10,1.3)):
            rows.append(check(insert(radius,length,notch),
                              verify.insert(radius,length,notch),
                              f"insert {radius} {length} {notch}"))
    for kind in ("corner","support"):
        for rear in (False,True):
            for options in ({},{"rail":9},{"driver":19},{"screw":9},{"seat":4.5}):
                native={("rail_bore" if k=="rail" else "bore" if k=="screw" else k):v
                        for k,v in options.items()}
                if kind=="corner":
                    shape=corner(**native)
                    if rear:
                        shape=shape.mirror((1,-1,0))
                else:
                    shape=support(x=90 if rear else 35,rear=rear,**native)
                rows.append(check(shape,verify.bracket(kind,rear,**options),
                                  f"{kind} {'rear' if rear else 'front'} {options}"))
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(rows,indent=2)+"\n",encoding="utf-8")
    print(f"{len(rows)} states; {sum(r['probes_checked'] for r in rows)} material probes; "
          f"{sum(bool(r['errors']) for r in rows)} failing states")
    return int(any(r["errors"] for r in rows))


if __name__=="__main__":
    raise SystemExit(main())
