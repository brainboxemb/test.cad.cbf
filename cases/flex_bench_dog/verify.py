"""Original independent Flex Bench Dog geometry and experimental slot-roof variants.

---
rules: [CONE-01, CHAMFER-01, FILLET-01, EDGE-04, OUTLINE-02, PARAMETER-01, CONFIGURATION-01]
"""
from math import sqrt

from cases.spec import Case, Edit

SOURCE = "https://github.com/brainboxemb/catalog.cad.cbpf/tree/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/components/flex_bench_dog"
# hole, interference, rim, upper height, insertion, slot width, XY radius, installed
NOMINAL = (20,0.2,22,20,20,1.5,0.5,0)
STATES = (
    NOMINAL, (19.9,0.2,22,20,20,1.5,0.5,0), (20,0.3,22,20,20,1.5,0.5,0),
    (20,0.2,22.2,20,20,1.5,0.5,0), (20,0.2,22,20,20,1.6,0.5,0),
    (20,0.2,22,20,20,1.5,0.6,0), (20,0.2,22,20,20,1.5,0.5,1),
    (20,0.2,22,25,20,1.5,0.5,0), (20,0.2,22,20,15,1.5,0.5,0),
    (20,0.2,22,25,15,1.5,0.5,0), (20,0.2,22,25,15,1.5,0.5,1),
)
# Original catalog values, not candidate measurements.
FLAT = (11711.40681062187,11595.461849569434,11740.047820955848,
        11721.507031003151,11652.374848217261,11709.896013692185,
        11654.439532946024,13282.203137416764,10415.975172082803,
        11986.771498877701,11943.981054346315)
# Independent CadQuery construction, using a pre-rounded cutter.
ROUNDED = (11715.368438255495,11599.401972183463,11744.013869776858,
           11725.468658636999,11656.313591926077,11713.84843053611,
           11658.392318665283,13286.164765048405,10419.939748569217,
           11990.736075360317,11947.933840066169)
ARCH = {0:11720.665149080947,4:11662.852011153773,5:11719.225170757289,
        6:11663.677711758326,9:11996.036557131072,10:11953.21923315571}


def expected(index=0,mode="flat",roof=0.5):
    """Check all four slot mouths, root, entry bevel, collar and exact logo islands."""
    hole,e,rim,above,ins,width,corner,installed = STATES[index]
    half = width/2
    probes = [
        ((0,0,-3.9),True), ((0,0,-4.1),False),
        ((3,3,-ins+0.2),True), ((0,0,-ins+0.2),False),
        ((0,0,above-0.3),False), ((0,2,above-0.3),True),
        ((-sqrt(3),-1,above-0.3),True), ((sqrt(3),-1,above-0.3),True),
        ((0,-2,above-0.3),False), ((-sqrt(3),1,above-0.3),False),
        ((sqrt(3),1,above-0.3),False), ((0,4,above-0.3),False),
        ((2*sqrt(3),0,above-0.3),False), ((-2*sqrt(3),0,above-0.3),False),
        ((5,0,above-0.3),True), ((0,0,above-0.7),True),
        ((rim/2-0.15,0,1.25),True), ((rim/2-0.15,0,0.25),False),
        ((hole/2-0.1,0,above-0.2),False), ((hole/2-0.7,0,above-0.2),True),
    ]
    for sign in (-1,1):
        for swap in (False,True):
            def point(u,v,z):
                return (v,sign*u,z) if swap else (sign*u,v,z)
            # Below the spring line the slot width and original four legs are unchanged.
            probes.extend(((point(8,half-0.08,-6),False),
                           (point(8,half+0.08,-6),True),
                           (point(8,0,-4.05),False),
                           (point(8,0,-3.95),True)))
            # Near the former square corner: the arc must retain material
            # while the original flat roof removes it.
            probes.append((point(8,half-0.04,-4.08),mode!="flat"))
            # Measure the actual vertical roof curve on both sides of each mouth.
            # The crown stays at -4; a true arch differs from a small fillet.
            for fraction in (0.2,0.5,0.8):
                for across in (-1,1):
                    offset = fraction*half
                    if mode == "flat":
                        height = -4
                    else:
                        radius = half if mode=="arch" else roof
                        dx = max(0,offset-(half-radius))
                        height = -4-radius+sqrt(radius**2-dx**2)
                    probes.extend((
                        (point(8,across*offset,height-0.02),False),
                        (point(8,across*offset,height+0.02),True),
                    ))
    for sx in (-1,1):
        for sy in (-1,1):
            # The original reentrant XY corner retains its independent radius.
            probes.append(((sx*(half+0.03),sy*(half+0.03),-8),False))
            probes.append(((sx*(half+corner+0.08),sy*(half+corner+0.08),-8),True))
    volume = FLAT[index] if mode=="flat" else ARCH[index] if mode=="arch" else ROUNDED[index]
    if mode=="rounded" and roof!=0.5:
        assert index==0 and roof==0.6
        volume = 11717.123212717132
    return volume,((-rim/2,-rim/2,-ins),(rim/2,rim/2,above)),tuple(probes)


def dimension_edits(mode):
    """Original five dimension changes and restoration, then independent heights."""
    for name,value,nominal,index in (
        ("hole_diameter_mm",19.9,20,1),("interference_mm",0.3,0.2,2),
        ("rim_diameter_mm",22.2,22,3),("slot_width_mm",1.6,1.5,4),
        ("slot_corner_radius_mm",0.6,0.5,5),
    ):
        yield Edit(name,f"{value} mm",*expected(index,mode),tolerance=0.05)
        yield Edit(name,f"{nominal} mm",*expected(0,mode),tolerance=0.05)
    for name,value,index in (("above_worktop_mm",25,7),("above_worktop_mm",20,0),
                             ("insertion_length_mm",15,8),("above_worktop_mm",25,9),
                             ("above_worktop_mm",20,8),("insertion_length_mm",20,0)):
        yield Edit(name,f"{value} mm",*expected(index,mode),tolerance=0.05)


def cases():
    yield Case("flex_bench_dog/flat","Original catalog baseline, native collar/entry/head chamfers and rounded XY cross.",
               *expected(),origin=SOURCE,solids=1,tolerance=0.05,
               edits=tuple(dimension_edits("flat")))
    for name in ("rounded-tool","rounded-after-cut"):
        yield Case("flex_bench_dog/"+name,"Experimental continuous R0.5 slot roof; unchanged 4 mm root and XY corner rounds.",
                   *expected(mode="rounded"),origin=SOURCE,solids=1,tolerance=0.05,
                   edits=tuple(dimension_edits("rounded"))+(
                       Edit("slot_roof_radius_mm","0.6 mm",*expected(mode="rounded",roof=0.6),tolerance=0.05),
                       Edit("slot_roof_radius_mm","0.5 mm",*expected(mode="rounded"),tolerance=0.05)))
    yield Case("flex_bench_dog/arched-slot","Experimental full semicircular mouths, two vertical arcs with original XY cross below the spring line.",
               *expected(mode="arch"),origin=SOURCE,solids=1,tolerance=0.05,
               edits=tuple(Edit(name,f"{value} mm",*expected(index,"arch"),tolerance=0.05)
                           for name,value,index in (("slot_width_mm",1.6,4),("slot_width_mm",1.5,0),
                                                    ("slot_corner_radius_mm",0.6,5),("slot_corner_radius_mm",0.5,0))))
    yield Case("flex_bench_dog/flat-revolved","Same original geometry via a revolved stem; Free/Installed native configuration rows.",
               *expected(),origin=SOURCE,solids=1,tolerance=0.05,
               edits=tuple(Edit("configuration",name,*expected(index),tolerance=0.05,operation="configuration")
                           for name,index in (("Installed",6),("Free",0),("Installed",6),("Free",0))))

    for name,mode in (("flat-revolved-direct","flat"),("arched-revolved-direct","arch")):
        yield Case("flex_bench_dog/"+name,"Free/Installed directly edited in the native design, separate from the configuration-table case.",
                   *expected(mode=mode),origin=SOURCE,solids=1,tolerance=0.05,
                   edits=tuple(Edit("installed",str(value),*expected(index,mode),tolerance=0.05)
                               for value,index in ((1,6),(0,0),(1,6),(0,0))))
