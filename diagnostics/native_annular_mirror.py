"""Diagnostic only: native MCP commands, not the CBF model translator."""
from math import pi, isclose
import json
from cbf.backends import Command, MitCad

PLATE = 80 * 40 * 10
RING = pi * (8**2 - 3**2) * 6

def add(cad, uid, definition):
    print("add_feature", uid, json.dumps(definition), flush=True)
    return cad.design.run(Command("add_feature", {"uid":uid,"def":definition}))

def setup(cad):
    add(cad,"F1",{"type":"box","plane":{"origin":[0,0,-5],"normal":[0,0,1],"x_axis":[1,0,0]},"corner":[-40,-20],"length":80,"width":40,"height":10,"symmetric":False,"operation":"new_body","participants":[]})
    sketch={"type":"sketch","plane":"xy","frame":{"origin":[0,0,5],"x_axis":[1,0,0],"y_axis":[0,1,0]},"entities":[{"id":"p5","type":"point","at":[-20,0]},{"id":"c1","type":"circle","center":"p5","radius":8},{"id":"c2","type":"circle","center":"p5","radius":3}],"constraints":[],"dimensions":[]}
    add(cad,"F2",sketch)
    regions=cad.design.query("profiles",sketch="F2")
    print("REGIONS",json.dumps(regions),flush=True)
    return regions

def measure(cad):
    bodies=cad.measure()
    print("MEASURE",[(b.volume,b.minimum,b.maximum) for b in bodies],flush=True)
    return len(bodies),sum(b.volume for b in bodies)

def main():
    with MitCad() as cad:
        regions=setup(cad)
    for i in range(len(regions)):
        stage="setup"
        try:
            with MitCad() as cad:
                regions=setup(cad)
                stage="native annular join"
                add(cad,"F3",{"type":"extrude","operation":"join","participants":["F1.b0"],"extent":{"type":"distance","distance":6},"profiles":[{"sketch":"F2","region":regions[i]["region"]}],"flip":False})
                n,v=measure(cad)
                if n!=1 or not isclose(v,PLATE+RING,abs_tol=0.01,rel_tol=0):
                    print("REGION_NOT_ANNULUS",i,flush=True)
                    continue
                print("ANNULAR_JOIN_PASS",flush=True)
                stage="native feature mirror"
                add(cad,"F4",{"type":"mirror","objects":{"type":"features","features":["F3"]},"plane":"yz","compute":"identical","combine":False})
                n,v=measure(cad)
                assert n==1 and isclose(v,PLATE+2*RING,abs_tol=0.01,rel_tol=0),(n,v)
                print("ANNULAR_JOIN_AND_MIRROR_PASS",flush=True)
                return
        except Exception as exc:
            print("PROBE_REFUSAL",i,stage,type(exc).__name__,str(exc),flush=True)
    raise RuntimeError("No native annular join and mirror passed; inspect stage and native responses.")

if __name__=="__main__":
    main()
