"""Compare downloaded native CAD STEP exports with independent shelf solids.

Run in the separate CadQuery reference environment, from the repository root.
Pass an extracted measurement artifact containing solidcraft/ or mitcad/.
"""
import argparse
import json
from pathlib import Path

from cases.bathroom_shelf.reference.shelf_reference import tray,support,cheek
from cases.bathroom_shelf.reference.hardware_reference import hardware
from verification.equivalence import read_one,difference_volume


def compare_exports(results,cad,include_hardware=False):
    """Measure both directional material differences, without fitting shapes."""
    rows=[]
    for mode in ("original","api"):
        for kind,builder,suffix in (("tray",tray,"groove"),("support",support,"rail"),
                                    ("housing",cheek,"key"),("cover",cheek,"slot")):
            name=f"{kind}-{mode}"
            rows.append(compare(results,cad,name,builder(mode+"-"+suffix)))
    if include_hardware:
        for kind in ("bolt","sleeve","washer","nut"):
            rows.append(compare(results,cad,"guide-"+kind,hardware(kind)))
    return rows


def compare(results,cad,name,shape):
    """Compare one valid reference solid against its unchanged CAD STEP."""
    path=results/cad/"bathroom_shelf"/name/"model.step"
    row={"backend":cad,"case":name,"step":str(path),"tolerance_mm3":0.1}
    try:
        actual=read_one(path)
        if not shape.isValid() or len(shape.Solids())!=1:
            raise ValueError("Invalid reference solid")
        a=difference_volume(actual,shape.wrapped)
        b=difference_volume(shape.wrapped,actual)
        row.update(cad_only_mm3=a,reference_only_mm3=b,
                   status="equal" if a+b<=0.1 else "different")
    except Exception as error:
        row.update(status="error",problem=f"{type(error).__name__}: {error}")
    return row


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results",type=Path,required=True)
    parser.add_argument("--cad",choices=("solidcraft","mitcad"),required=True)
    parser.add_argument("--include-hardware",action="store_true")
    parser.add_argument("--output",type=Path,default=Path("build/reference/bathroom_shelf/export-comparison.json"))
    args=parser.parse_args()
    rows=compare_exports(args.results,args.cad,args.include_hardware)
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(rows,indent=2)+"\n",encoding="utf-8")
    for row in rows:
        print(row)
    return int(any(row["status"]!="equal" for row in rows))


if __name__=="__main__":
    raise SystemExit(main())
