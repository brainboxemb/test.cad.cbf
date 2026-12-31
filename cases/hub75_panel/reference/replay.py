"""Reproduce the fixed independent HUB75 reference and optional STEP comparisons."""
import argparse
import json
from itertools import combinations
from pathlib import Path

import cadquery as cq

from cases.hub75_panel.verify import PARTS, cases, housing_probes, detail_probes
from cases.hub75_panel.reference.panel_reference import basic, detailed


def measure(shape,volume,bounds,label,tolerance):
    """Check a closed single solid against the catalog values."""
    b=shape.BoundingBox()
    limits=((b.xmin,b.ymin,b.zmin),(b.xmax,b.ymax,b.zmax))
    actual=shape.Volume(tol=1e-10)
    errors=[]
    if not shape.isValid() or len(shape.Solids())!=1:
        errors.append("Invalid reference solid")
    if abs(actual-volume)>tolerance:
        errors.append("Volume mismatch")
    if any(abs(a-e)>1e-4 for row,wanted in zip(limits,bounds,strict=True)
           for a,e in zip(row,wanted,strict=True)):
        errors.append("Bounds mismatch")
    return {"state":label,"volume_mm3":actual,"expected_volume_mm3":volume,
            "bounds":limits,"errors":errors}


def probes(shapes,points,label):
    """Check local material in one solid or the union of separate bodies."""
    wrong=[(p,w) for p,w in points
           if any(s.isInside(cq.Vector(*p),1e-7) for s in shapes)!=w]
    return {"state":label,"count":len(points),"wrong":wrong,
            "errors":["Material probe mismatch"] if wrong else []}


def compare_exports(folder,cad,references):
    """Match the actual STEP bodies to independent bounds, then compare material."""
    from verification.equivalence import difference_volume
    rows=[]
    for case in cases():
        name=case.id.split("/")[-1]
        for filename in ("model.step","nominal-reopened.step"):
            path=folder/cad/case.id/filename
            rows.extend(compare_state(path,cad,name,case,references))
    return rows


def compare_state(path,cad,name,case,references):
        """Compare every placed solid in one original or reopened export."""
        rows=[]
        try:
            actual=list(cq.importers.importStep(str(path)).solids().vals())
            refs=({"Basic":references["Basic"]} if name=="basic"
                  else {"Housing":references["Housing"]} if name.startswith("housing")
                  else {k:v for k,v in references.items() if k!="Basic"})
            if len(actual)!=len(refs):
                raise ValueError(f"Expected {len(refs)} solids, got {len(actual)}")
            for part,shape in refs.items():
                target=shape.BoundingBox()
                bounds=(target.xmin,target.ymin,target.zmin,target.xmax,target.ymax,target.zmax)
                def match(s):
                    b=s.BoundingBox()
                    return all(abs(a-e)<1e-4 for a,e in zip(
                        (b.xmin,b.ymin,b.zmin,b.xmax,b.ymax,b.zmax),bounds,strict=True))
                matches=[s for s in actual if match(s)]
                if len(matches)!=1:
                    raise ValueError(f"{part}: expected one matching set of bounds")
                s=matches[0]
                actual.remove(s)
                a=difference_volume(s.wrapped,shape.wrapped)
                b=difference_volume(shape.wrapped,s.wrapped)
                rows.append({"state":f"{cad}/{name}/{path.name}/{part}","cad_only_mm3":a,
                             "reference_only_mm3":b,
                             "errors":["Material difference"] if a+b>case.tolerance else []})
        except Exception as error:
            rows.append({"state":f"{cad}/{name}/{path.name}","errors":[f"{type(error).__name__}: {error}"]})
        return rows


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path,default=Path("build/reference/hub75_panel"))
    parser.add_argument("--results",type=Path,help="Extracted CAD measurement artifact")
    parser.add_argument("--cad",choices=("solidcraft","mitcad"))
    args=parser.parse_args()
    if bool(args.results)!=bool(args.cad):
        parser.error("--results and --cad must be used together")
    args.output.mkdir(parents=True,exist_ok=True)
    shapes=detailed()
    b=basic()
    case=next(cases())
    rows=[measure(b,case.volume,case.bounds,"Basic",case.tolerance),
          probes([b],case.probes,"Basic material")]
    for part in PARTS:
        rows.append(measure(shapes[part.name],part.volume,part.bounds,part.name,0.05))
        cq.exporters.export(shapes[part.name],str(args.output/(part.name.replace(" ","-")+".step")))
    cq.exporters.export(b,str(args.output/"Basic.step"))
    rows.append(probes([shapes["Housing"]],housing_probes(),"Housing material"))
    rows.append(probes(shapes.values(),housing_probes()+detail_probes(),"Detailed material"))
    for (a,x),(bname,y) in combinations(shapes.items(),2):
        volume=x.intersect(y).Volume(tol=1e-10)
        rows.append({"state":f"{a} / {bname}","overlap_mm3":volume,
                     "errors":["Interference"] if volume>1e-7 else []})
    if args.results:
        rows.extend(compare_exports(args.results,args.cad,{"Basic":b,**shapes}))
    (args.output/"results.json").write_text(json.dumps(rows,indent=2)+"\n",encoding="utf-8")
    for row in rows:
        print(row["state"],"FAIL" if row["errors"] else "PASS",row["errors"])
    return int(any(row["errors"] for row in rows))


if __name__=="__main__":
    raise SystemExit(main())
