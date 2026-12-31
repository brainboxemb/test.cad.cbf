"""Compare the CBF API with direct native Hole feature patterns.

The stock is built through CBF. Hole and pattern commands in the native
experiment bypass CBF translation; no alternate hole geometry is substituted.
"""
import argparse
import json
from math import pi
from pathlib import Path

from cbf import Box
from cbf.backends import BACKENDS, Command
from cbf.forge import Forge

from verification.geometry import inspect
from verification.measure import native_measure
from verification.native_persistence import reopen
from verification.native_edits import change


def expected(kind, count, diameter):
    """Analytic volume and material points for a 100 x 40 x 10 plate."""
    r = diameter / 2
    removed = pi * r**2 * 10
    if kind == "countersink":
        h = 5 - r
        removed += pi * h * (25 + 5*r - 2*r**2) / 3
    points = []
    for i in range(5):
        x = -40 + 20*i
        active = i < count
        points.extend([
            ((x, 0, -4), not active),
            ((x, r-0.1, 0), not active),
            ((x, r+0.1, 0), True),
            ((x, 3.5, 4), not (active and kind == "countersink")),
            ((x, 5.2, 4), True),
        ])
    return 40000 - count*removed, points


def native_build(backend, forge, cad, kind):
    """Create one actual Hole and repeat the observed feature, not a tool body."""
    forge.build(Box(100, 40, 10).node)
    if cad == "solidcraft":
        from cbf.backends.solidcraft.builder import call
        def run(command, **params):
            return call(backend._open(), Command(command, params))
        run("parameters.add", name="n", expression="3", unit="")
        run("parameters.add", name="d", expression="5 mm", unit="mm")
        options = {"type":"countersink","cs_diameter":10,"cs_angle":90} if kind=="countersink" else {}
        seed = run("solid.hole", position=[-40,0,5], diameter="d", **options)
        feature = seed.get("name") or run("timeline.inspect", feature=seed["feature"])["name"]
        pattern = run("solid.pattern.rectangular", features=[feature], dir1=[1,0,0], count1="n", spacing1=20)
        return {"seed":seed,"pattern":pattern,"source":feature}
    def run(command, **params):
        return backend.design.run(Command(command, params))
    run("add_parameter", name="n", value="3")
    run("add_parameter", name="d", value="5 mm")
    hole = {
        "type":"hole", "placement":{"type":"face","body":"F1.b0",
            "face":"F1:top","points":[[-40,0,5]]},
        "diameter":"d", "extent":{"type":"through_all"},
        "participants":["F1.b0"],
    }
    if kind == "countersink":
        hole["kind"] = {"type":"countersink","diameter":10,"angle":pi/2}
    seed = run("add_feature", uid="F2", **{"def":hole})
    pattern = run("add_feature", uid="F3", **{"def":{
        "type":"rectangular_pattern", "distance_type":"spacing",
        "objects":{"type":"features","features":["F2"]}, "compute":"identical",
        "direction1":{"axis":{"type":"origin","axis":"x"},
                      "quantity":"n","distance":20},
    }})
    return {"seed":seed,"pattern":pattern,"source":"F2"}


def measure_state(forge, folder, kind, label, count, diameter):
    """Check both CAD and STEP volume, count, bounds and hole locations."""
    volume, probes = expected(kind, count, diameter)
    native = native_measure(forge)
    path = folder / (label+".step")
    forge.save(path)
    step = inspect(path, probes)
    errors = []
    for key, actual in (("native volume",native["volume"]),("STEP volume",step["step_volume"])):
        if abs(actual-volume)>0.02:
            errors.append(f"{key}: {actual}, expected {volume}")
    if native["solids"]!=1 or step["step_solids"]!=1:
        errors.append("Expected one solid")
    if any(abs(a-b)>1e-4 for row,wanted in zip(native["bounds"],((-50,-20,-5),(50,20,5)),strict=True)
           for a,b in zip(row,wanted,strict=True)):
        errors.append("Wrong plate bounds")
    if any(p["actual"]!=p["expected"] for p in step["points"]):
        errors.append("Wrong material at hole locations")
    return {"state":label,"count":count,"diameter":diameter,
            "expected_volume":volume,"native":native,"step":step,"errors":errors}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cad",required=True,choices=("solidcraft","mitcad"))
    parser.add_argument("--output",type=Path,default=Path("build/probes/hole_pattern"))
    args = parser.parse_args()
    folder = args.output / args.cad
    folder.mkdir(parents=True,exist_ok=True)
    messages = []
    backend = BACKENDS[args.cad](on_message=messages.append)
    report = {"backend":args.cad,"native":[]}
    with Forge(backend) as forge:
        # Keep the existing user-facing API observation separate.
        try:
            forge.build(forge.load_model(Path(__file__).with_name("model.py")))
            report["public_api"] = {"status":"built",
                "measurement":native_measure(forge)}
        except Exception as error:
            report["public_api"] = {"status":"refused","exception":type(error).__name__,
                "message":str(error)}
        (folder/"public-api-commands.txt").write_text("\n".join(map(str,messages)))
        print("Public API:",report["public_api"])
        for kind in ("through","countersink"):
            messages.clear()
            case = folder/kind
            case.mkdir(exist_ok=True)
            row = {"kind":kind,"states":[]}
            stage = "native build"
            try:
                row["features"] = native_build(backend,forge,args.cad,kind)
                stage = "initial measurement"
                row["states"].append(measure_state(forge,case,kind,"initial",3,5))
                stage = "native save/reopen"
                reopen(backend,forge,args.cad,case/("model"+backend.design_ending))
                row["states"].append(measure_state(forge,case,kind,"reopened",3,5))
                stage = "native parameter edits"
                for i,(name,value,n,d) in enumerate((
                    ("n","5",5,5),("d","6 mm",5,6),("n","2",2,6),
                    ("d","5 mm",2,5),("n","3",3,5),
                ),1):
                    change(backend,args.cad,name,value)
                    row["states"].append(measure_state(forge,case,kind,f"edit-{i}",n,d))
                row["status"] = "passed" if not any(s["errors"] for s in row["states"]) else "failed"
            except Exception as error:
                row.update(status="error",stage=stage,exception=type(error).__name__,message=str(error))
            report["native"].append(row)
            (case/"commands.txt").write_text("\n".join(map(str,messages)),encoding="utf-8")
            print(kind,row["status"],row.get("message",""),[(s["state"],s["errors"]) for s in row["states"]])
    (folder/"results.json").write_text(json.dumps(report,indent=2,default=str),encoding="utf-8")
    return int(any(row["status"]!="passed" for row in report["native"]))


if __name__=="__main__":
    raise SystemExit(main())
