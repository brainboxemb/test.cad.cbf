"""Recalculate every stored bench-dog reference state, including material probes.

Run in the separate reference environment from the repository root:
python -m cases.flex_bench_dog.reference.replay

Never modify the stored expectations automatically. A discrepancy needs review.
"""
import argparse
import json
from pathlib import Path
from math import isclose

import cadquery as cq

from cases.flex_bench_dog.verify import ARCH, FLAT, ROUNDED, STATES, expected
from cases.flex_bench_dog.reference.roof_reference import measure


def states():
    """Enumerate all stored targets once, including unused configuration controls."""
    for mode, indices, roof in (
        ("flat", range(len(FLAT)), 0),
        ("rounded", range(len(ROUNDED)), 0.5),
        ("arch", sorted(ARCH), 0),
    ):
        for index in indices:
            yield mode, index, roof
    yield "rounded", 0, 0.6


def check(mode, index, roof, export_dir=None):
    """Compare the independent solid with checked-in numerical expectations."""
    volume, bounds, probes = expected(index, mode, roof)
    shape = measure(*STATES[index], roof=roof,
                    mode="arch" if mode == "arch" else "fillet")
    measured = shape.Volume(tol=1e-10)
    box = shape.BoundingBox()
    limits = ((box.xmin, box.ymin, box.zmin), (box.xmax, box.ymax, box.zmax))
    wrong = []
    for point, wanted in probes:
        actual = shape.isInside(cq.Vector(*point), tolerance=1e-7)
        if actual != wanted:
            wrong.append({"point": point, "expected": wanted, "actual": actual})
    errors = []
    if not isclose(volume, measured, rel_tol=0, abs_tol=0.05):
        errors.append("Volume differs from stored target")
    if any(abs(a-b)>0.0001 for row, target in zip(limits, bounds, strict=True)
           for a,b in zip(row, target, strict=True)):
        errors.append("Bounds differ from stored target")
    if wrong:
        errors.append("Material probes differ from stored targets")
    result = {
        "mode":mode,"state":index,"parameters":STATES[index],"roof_radius_mm":roof,
        "expected_volume_mm3":volume,"volume_mm3":measured,
        "expected_bounds_mm":bounds,"bounds_mm":limits,
        "probes_checked":len(probes),"wrong_probes":wrong,"errors":errors,
    }
    if export_dir is not None:
        filename = f"{mode}-{index:02}-roof-{roof:g}.step"
        cq.exporters.export(shape,str(export_dir/filename))
        result["step_file"] = filename
    return result


def main():
    """Write reproducible evidence, optionally export the independently built STEP."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--nominal-only", action="store_true",
                        help="Check just the four nominal-parameter roof states")
    parser.add_argument("--export-step", action="store_true",
                        help="Also write independent STEP files beside the JSON report")
    parser.add_argument("--output", type=Path,
                        default=Path("build/reference/flex_bench_dog"))
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    rows = []
    for mode,index,roof in states():
        if args.nominal_only and index != 0:
            continue
        row = check(mode,index,roof,args.output if args.export_step else None)
        rows.append(row)
        print(f"{mode} state {index} roof {roof:g}: "
              f"{'FAIL' if row['errors'] else 'PASS'}, "
              f"volume {row['volume_mm3']:.9f} mm³, "
              f"{row['probes_checked']-len(row['wrong_probes'])}/{row['probes_checked']} probes")
    report = {"cadquery_version":cq.__version__,"results":rows}
    (args.output/"results.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    print(f"Results: {args.output/'results.json'}")
    return int(any(row["errors"] for row in rows))


if __name__ == "__main__":
    raise SystemExit(main())
