"""Compare every actual CAD STEP state with the independently rebuilt STEP.

Generate the reference files with replay.py first. Extract the measurement
artifacts into a directory containing solidcraft/ and mitcad/.
"""
import argparse
import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from verification.equivalence import compare

GROUPS = (
    (("coaxial-extrudes","coaxial-cylinders"),"coaxial","20","15"),
    (("chamfer-then-fillet","octagonal-then-fillet"),"rounded_octagon","2","1"),
    (("overlapping-features","overlapping-explicit"),"overlapping","25","26"),
    (("lid-ribs-explicit","lid-ribs-patterned"),"lid","11.7","13"),
)


def compare_state(task):
    """Measure both directional material differences without aligning shapes."""
    cad,name,file,actual,reference = task
    row = {"backend":cad,"case":name,"file":file,
           "actual":str(actual),"reference":str(reference)}
    try:
        row.update(compare(actual,reference,0.05))
    except Exception as error:
        row.update(status="error",problem=f"{type(error).__name__}: {error}")
    return row


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results",type=Path,required=True)
    parser.add_argument("--reference",type=Path,default=Path("build/reference/solidcraft_oracle"))
    parser.add_argument("--cad",choices=("both","solidcraft","mitcad"),default="both")
    parser.add_argument("--workers",type=int,default=4)
    parser.add_argument("--output",type=Path,default=Path("build/reference/solidcraft_oracle/export-comparison.json"))
    args=parser.parse_args()
    cads=("solidcraft","mitcad") if args.cad=="both" else (args.cad,)
    tasks=[(cad,name,file,args.results/cad/"solidcraft_oracle"/name/file,
            args.reference/f"{kind}-{value}.step")
           for cad in cads for names,kind,nom,edit in GROUPS for name in names
           for file,value in (("model.step",nom),("edit-01.step",edit),("edit-02.step",nom))]
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        rows=list(pool.map(compare_state,tasks))
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(rows,indent=2)+"\n",encoding="utf-8")
    for row in rows:
        print(row["backend"],row["case"],row["file"],row["status"],
              row.get("difference_mm3"),row.get("problem",""))
    return int(any(row["status"]!="equal" for row in rows))


if __name__=="__main__":
    raise SystemExit(main())
