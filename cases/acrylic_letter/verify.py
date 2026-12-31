"""Check original acrylic clamp subparts against catalog and analytic references.

---
rules: [FILLET-01, EDGE-04, CUT-01, FACE-01, PARAMETER-01]
"""
from math import sqrt
from dataclasses import replace

from cases.spec import Case, Edit, Part, NativeAssembly

SOURCE = "https://github.com/brainboxemb/catalog.cad.cbpf/tree/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/components/acrylic_letter_clamp"


def jaw(extension, radius):
    """Original independent CadQuery volumes and bounds, not CBF outputs."""
    volume, zmin = {
        (4, 0.2): (2891.225982716869, 8.944151844011227),
        (5, 0.2): (2999.191646422977, 8.944151844011227),
        (4, 0.15): (2892.611621971813, 8.924780549675086),
    }[(extension, radius)]
    face = 33.4 + extension
    root = face - 3
    probes = (
        ((face+1, 0, 12), True), ((root+0.5, 0, 11), True),
        ((root-0.1, 0, 11), False), ((face-1, 0, 14), False),
        ((29, 0, 17), True), ((29, 0, 15.9), False),
        ((29, 27.1, 17), False), ((face+3.1, 0, 12), False),
        ((face+2, 26.5, 17), True),
    )
    return volume, ((28, -27, zmin), (face+3, 27, 18.2)), probes


def polygon_area(points):
    """Shoelace area of a closed planar polygon."""
    return abs(sum(x*v-u*y for (x,y),(u,v) in
                   zip(points, points[1:]+points[:1])))/2


def frame():
    """Calculate the original sharp intermediate from disjoint removed regions.

    Pad cuts end at Z7, X openings start at Z10, and guide cuts are
    outside X24. They do not overlap in positive volume.
    """
    left = [
        (-33.2,-3.2),(-27,-3.2),(-26,-1.7),(-26,-0.2),
        (-30.2,-0.2),(-30.2,2.7),(-30,3.2),(-30,4.7),
        (-30.2,5.2),(-30.2,10),
    ]
    half_below = left[:-1] + [(-30.2,7),(-33.2,7)]
    right = [(-x,z) for x,z in reversed(left)]
    section = left + right + [
        (33.2,7),(37.2,7),(37.2,15),(33.2,15),(33.2,13),
        (-33.2,13),(-33.2,15),(-37.2,15),(-37.2,7),(-33.2,7),
    ]
    tip = 3*sqrt(2)
    side = [(tip,0),(10,-7),(24,-7),(24,7),(10,7)]
    end = [(0,tip),(10,13),(24,13),(24,28),(-24,28),(-24,13),(-10,13)]
    volume = 56*polygon_area(section) - 40*2*polygon_area(half_below)
    volume -= 6*(polygon_area(side)+polygon_area(end))
    volume -= 2*56*3*(4.8+2.8)/2
    probes = (
        ((0,0,11.5),True), ((20,0,11.5),False),
        ((0,22,11.5),False), ((10,10,11.5),True),
        ((-32,10,0),True), ((32,-10,0),True),
        ((-32,0,0),False), ((32,20,0),False),
        ((0,0,5),False), ((35.5,0,11),False),
        ((35.5,0,14.4),True), ((36.9,10,7.3),True),
        ((38,0,11),False),
    )
    return volume, ((-37.2,-28,-3.2),(37.2,28,15)), probes


def original_cases():
    """Test the actual rounded jaw and the exact pre-fillet frame separately."""
    yield Case("acrylic_letter/side-jaw",
               "Original side-dovetail jaw, all 27 prism edges rounded, with rail-extension and radius edits.",
               *jaw(4,0.2),origin=SOURCE,solids=1,tolerance=0.05,
               edits=tuple(Edit(name,f"{value} mm",*jaw(extension,radius),tolerance=0.05)
                           for name,value,extension,radius in (
                               ("rail_extension_mm",5,5,0.2),
                               ("rail_extension_mm",4,4,0.2),
                               ("fillet_radius_mm",0.15,4,0.15),
                               ("fillet_radius_mm",0.2,4,0.2))))
    yield Case("acrylic_letter/side-frame-before-rounding",
               "Original hooked X-frame and side guide cuts, intermediate immediately before final all-edge rounding.",
               *frame(),origin=SOURCE,solids=1,tolerance=0.05)

    yield Case("acrylic_letter/side-frame",
               "Full original side frame, with all surviving edges selected for the final native rounds.",
               *rounded_frame(4,0.2),origin=SOURCE,solids=1,tolerance=0.05,
               edits=tuple(Edit(name,f"{value} mm",*rounded_frame(extension,radius),
                                tolerance=0.05)
                           for name,value,extension,radius in original_edits()))
    yield Case("acrylic_letter/letter-h",
               "Original native DejaVu Sans Bold H, rotated 90 degrees above the support.",
               *glyph(),origin=SOURCE,solids=1,tolerance=0.05)
    yield Case("acrylic_letter/side-assembly",
               "Complete original side-guide clamp with two linked jaws, wood and acrylic H.",
               *assembly(4,0.2),origin=SOURCE,solids=5,tolerance=0.05,
               parts=parts(4,0.2),edits=tuple(
                   Edit(name,f"{value} mm",*assembly(extension,radius),solids=5,
                        tolerance=0.05,parts=parts(extension,radius))
                   for name,value,extension,radius in original_edits()))

    yield Case("acrylic_letter/vertical-bridge",
               "Original separate X bridge, four dovetail tails and all final edge rounds.",
               *vertical_bridge(0.2),origin=SOURCE,solids=1,tolerance=0.05,
               edits=tuple(Edit("fillet_radius_mm",f"{radius} mm",*vertical_bridge(radius),
                                tolerance=0.05) for radius in (0.15,0.2)))
    yield Case("acrylic_letter/vertical-rail",
               "Original side rail, four retaining-pad locations across the pair, inward entry and outer stop sockets.",
               *vertical_rail(5,0.2),origin=SOURCE,solids=1,tolerance=0.05,
               edits=tuple(Edit(name,f"{value} mm",*vertical_rail(wall,radius),
                                tolerance=0.05)
                           for name,value,wall,radius in (
                               ("side_wall_mm",6,6,0.2),("side_wall_mm",5,5,0.2),
                               ("fillet_radius_mm",0.15,5,0.15),("fillet_radius_mm",0.2,5,0.2))))
    yield Case("acrylic_letter/vertical-jaw",
               "Original three inward teeth and lower-stop notch, all final rounds and native clearance edits.",
               *vertical_jaw(5,0.2,0.24),origin=SOURCE,solids=1,tolerance=0.05,
               edits=tuple(Edit(name,f"{value} mm",*vertical_jaw(wall,radius,clearance),
                                tolerance=0.05)
                           for name,value,wall,radius,clearance in (
                               ("side_wall_mm",6,6,0.2,0.24),("side_wall_mm",5,5,0.2,0.24),
                               ("fillet_radius_mm",0.15,5,0.15,0.24),("fillet_radius_mm",0.2,5,0.2,0.24),
                               ("dovetail_side_clearance_mm",0.16,5,0.2,0.16),
                               ("dovetail_side_clearance_mm",0.32,5,0.2,0.32),
                               ("dovetail_side_clearance_mm",0.24,5,0.2,0.24))))

    for name, oracle in (("top-frame",top_frame),("top-jaw",top_jaw),
                         ("top-assembly",top_assembly)):
        is_assembly = name=="top-assembly"
        yield Case("acrylic_letter/"+name,
                   "Original top dovetail with native draft and count-dependent features.",
                   *oracle(3,0.1,0.5),origin=SOURCE,solids=5 if is_assembly else 1,
                   tolerance=0.05,parts=top_parts(3,0.1,0.5) if is_assembly else (),
                   edits=tuple(Edit(name,value,*oracle(count,ratio,land),
                                    solids=5 if is_assembly else 1,tolerance=0.05,
                                    parts=top_parts(count,ratio,land) if is_assembly else ())
                               for name,value,count,ratio,land in top_edits()))
    for name,oracle in (("top-frame-loft",top_frame),("top-jaw-loft",top_jaw)):
        yield Case("acrylic_letter/"+name,
                   "Equivalent loft route for the original draft at fixed three-key count.",
                   *oracle(3,0.1,0.5),origin=SOURCE,solids=1,tolerance=0.05,
                   edits=tuple(Edit(name,value,*oracle(count,ratio,land),tolerance=0.05)
                               for name,value,count,ratio,land in top_edits()
                               if name!="dovetail_count"))
    yield Case("acrylic_letter/vertical-assembly",
               "Original seven-solid inward-insertion assembly, linked rails and jaws.",
               *vertical_assembly(5,0.2,0.24),origin=SOURCE,solids=7,tolerance=0.05,
               parts=vertical_parts(5,0.2,0.24),
               edits=tuple(Edit(name,f"{value} mm",*vertical_assembly(wall,radius,clearance),
                                solids=7,tolerance=0.05,parts=vertical_parts(wall,radius,clearance))
                           for name,value,wall,radius,clearance in vertical_edits()))

    for name,oracle,steps in (
        ("top-frame-loft-pattern",top_frame,(None,None,None)),
        ("top-jaw-loft-pattern",top_jaw,(None,)),
        ("top-assembly-loft-pattern",top_assembly,()),
        ("top-assembly-loft",top_assembly,()),
    ):
        is_assembly = name.startswith("top-assembly")
        fixed_count = name=="top-assembly-loft"
        yield Case("acrylic_letter/"+name,
                   "Original top guide using direct lofts and "+("three fixed stations." if fixed_count else "editable native feature patterns."),
                   *oracle(3,0.1,0.5),origin=SOURCE,solids=5 if is_assembly else 1,
                   tolerance=0.05,parts=top_parts(3,0.1,0.5) if is_assembly else (),
                   feature_steps=steps,
                   edits=tuple(Edit(name,value,*oracle(count,ratio,land),
                                    solids=5 if is_assembly else 1,tolerance=0.05,
                                    parts=top_parts(count,ratio,land) if is_assembly else ())
                               for name,value,count,ratio,land in top_edits()
                               if not fixed_count or name!="dovetail_count"))


def rounded_frame(extension, radius):
    """Use the original independent rounded frame data at all three states."""
    volume = {(4,0.2):9568.360122086493, (5,0.2):10464.291449507655,
              (4,0.15):9572.717879222082}[(extension,radius)]
    bounds = ((-33.2-extension,-28,-3.2),(33.2+extension,28,15))
    # These probes are well clear of the final rounded edges. The volume
    # and additional assembly checks retain the full original round target.
    probes = tuple(((point[0]+extension-4, *point[1:]) if point[0]>34 else point, expected)
                   for point, expected in frame()[2] if point[0] != 38)
    return volume, bounds, probes + (((33.2+extension+0.2,0,11),False),)


def glyph():
    """The original DejaVu Sans Bold H, scaled by its capital height."""
    return (6370.832763209781,
            ((-30,-26.885465505693237,13),(30,26.885465505693237,16)),
            (((0,0,14.5),True),((0,-24,14.5),True),((0,24,14.5),True),
             ((25,0,14.5),False),((-25,0,14.5),False),((31,0,14.5),False)))


def parts(extension, radius):
    """Preserve each catalog placement, not merely the assembly total volume."""
    fv,fb,_ = rounded_frame(extension,radius)
    jv,jb,_ = jaw(extension,radius)
    lv,lb,_ = glyph()
    mirrored = ((-jb[1][0],-jb[1][1],jb[0][2]),
                (-jb[0][0],-jb[0][1],jb[1][2]))
    return (Part("Base Frame",fv,fb), Part("Right Jaw",jv,jb),
            Part("Left Jaw",jv,mirrored),
            Part("Wooden Slat",60000,((-30,-50,0),(30,50,10))),
            Part("Acrylic Character",lv,lb))


def assembly(extension,radius):
    """Reference total, outer bounds, and probes in the assembled material."""
    return (sum(part.volume for part in parts(extension,radius)),
            ((-36.4-extension,-50,-3.2),(36.4+extension,50,18.2)),
            (((0,0,5),True),((0,0,14.5),True),((29,0,17),True),
             ((-29,0,17),True),((0,0,17),False),((0,51,5),False)))


def original_edits():
    """Original side-dovetail edit order; each pair returns to nominal."""
    return (("rail_extension_mm",5,5,0.2),("rail_extension_mm",4,4,0.2),
            ("fillet_radius_mm",0.15,4,0.15),("fillet_radius_mm",0.2,4,0.2))


def vertical_bridge(radius):
    """Original rounded bridge reference, including its non-rectangular bounds."""
    volume, ymax = {
        0.2:(2231.2980102630822,14.431193869821788),
        0.15:(2233.503351241093,14.448395402366343),
    }[radius]
    probes = (((0,0,11.5),True),((0,10,11.5),False),((10,10,11.5),True),
              ((27,10,11.5),True),((-27,-10,11.5),True),
              ((27,0,11.5),False),((29,10,11.5),False),
              ((27,10,13.2),False))
    return volume, ((-28.8,-ymax,10),(28.8,ymax,13)), probes


def vertical_rail(wall,radius):
    """Original rounded rail and independent stop/socket material checks."""
    volume = {(5,0.2):3268.7691881040464,
              (6,0.2):3787.8268519326125,
              (5,0.15):3271.180085171538}[(wall,radius)]
    mouth = 30.2+wall
    probes = (((mouth-0.5,0,5.5),True),((mouth-0.5,0,8),False),
              ((mouth-2,0,5.5),False),((mouth-2,0,3.8),True),
              ((mouth-0.5,10,9),True),((26,10,11.5),False),
              ((26,15,11.5),True),((28,10,-1),True),
              ((28,0,-1),False),((mouth+0.2,10,9),False),
              ((24.3,25,11.5),True))
    return volume, ((24,-28,-3.2),(mouth,28,13.5)), probes


def vertical_jaw(wall,radius,clearance):
    """Original rounded jaw at every declared wall, radius and clearance state."""
    volume = {(5,0.2,0.24):2392.8860397745066,
              (6,0.2,0.24):2835.2557034107463,
              (5,0.15,0.24):2394.4127818787306,
              (5,0.2,0.16):2412.959639696621,
              (5,0.2,0.32):2372.8124398523905}[(wall,radius,clearance)]
    mouth = 30.2+wall
    probes = (((mouth-0.5,0,5.5),False),((mouth-2,0,5.5),True),
              ((mouth-0.5,0,8),True),((mouth-2,10,8),False),
              ((29,0,17),True),((29,0,15.9),False),
              ((mouth-0.5,10,15),True),((mouth+0.2,10,15),False),
              ((mouth-2,20,7),True),((mouth-2,-20,7),True))
    return volume, ((28,-27,5),(mouth,27,18.2)), probes


# Nominal and changed-state references are from the original catalog's
# rounded_clamp_reference.py and model.expected.yml, not CAD test output.
TOP_VOLUMES = {
    (3,0.1,0.5):(5930.500476294751,1638.5942976330045),
    (2,0.1,0.5):(6377.086420708442,1451.6636664247958),
    (3,0.11,0.5):(5909.660464837353,1646.3655769015022),
    (3,0.1,0.6):(5927.46962673877,1637.701380362638),
}


def top_edits():
    """The original six count, draft ratio and land changes in their original order."""
    return (("dovetail_count","2",2,0.1,0.5),
            ("dovetail_count","3",3,0.1,0.5),
            ("dovetail_draft_ratio","0.11",3,0.11,0.5),
            ("dovetail_draft_ratio","0.1",3,0.1,0.5),
            ("dovetail_edge_land_mm","0.6 mm",3,0.1,0.6),
            ("dovetail_edge_land_mm","0.5 mm",3,0.1,0.5))


def top_frame(count,ratio,land):
    """Check all six possible sockets and material between them and around the X."""
    probes = [((0,0,11.5),True),((18,0,11.5),False),
              ((0,23,11.5),False),((10,10,11.5),True),
              ((32,10,0),True),((-32,-10,0),True),
              ((32,0,0),False),((32,22,0),False)]
    for sign in (-1,1):
        for y in (-20,0,20):
            active = y!=0 or count==3
            probes += [((sign*31,y,11.5),not active),
                       ((sign*31,y+6,11.5),True)]
    return TOP_VOLUMES[count,ratio,land][0],((-33.2,-28,-3.2),(33.2,28,13)),tuple(probes)


def top_jaw(count,ratio,land):
    """Check the lip, clear acrylic seat, key locations and fixed horizontal foot."""
    probes = [((29,0,17),True),((29,0,15.9),False),
              ((32,10,15),True),((32,10,12),False),((34,0,15),False)]
    for y in (-20,0,20):
        probes += [((27,y,11.5),y!=0 or count==3),
                   ((27,y+6,11.5),False),((27,y,10.1),False),
                   ((27,y,13.2),False)]
    return TOP_VOLUMES[count,ratio,land][1],((24,-27,10.2),(33.2,27,18.2)),tuple(probes)


def paired_parts(name,volume,bounds):
    """Two linked occurrences, the second rotated 180 degrees in world XY."""
    lo,hi = bounds
    return (Part("Right "+name,volume,bounds),
            Part("Left "+name,volume,((-hi[0],-hi[1],lo[2]),(-lo[0],-lo[1],hi[2]))))


def stock_parts():
    """The same wood and acrylic references apply to all three assemblies."""
    lv,lb,_ = glyph()
    return (Part("Wooden Slat",60000,((-30,-50,0),(30,50,10))),
            Part("Acrylic Character",lv,lb))


def top_parts(count,ratio,land):
    fv,fb,_ = top_frame(count,ratio,land)
    jv,jb,_ = top_jaw(count,ratio,land)
    return (Part("Base Frame",fv,fb),*paired_parts("Jaw",jv,jb),*stock_parts())


def top_assembly(count,ratio,land):
    return sum(p.volume for p in top_parts(count,ratio,land)),((-33.2,-50,-3.2),(33.2,50,18.2)),(
        ((0,0,5),True),((0,0,14.5),True),((29,0,17),True),((-29,0,17),True),
        ((0,0,17),False),((0,51,5),False))


def vertical_edits():
    """The original seven cumulative inward-insertion assembly edits."""
    return (("side_wall_mm",6,6,0.2,0.24),("side_wall_mm",5,5,0.2,0.24),
            ("fillet_radius_mm",0.15,5,0.15,0.24),("fillet_radius_mm",0.2,5,0.2,0.24),
            ("dovetail_side_clearance_mm",0.16,5,0.2,0.16),
            ("dovetail_side_clearance_mm",0.32,5,0.2,0.32),
            ("dovetail_side_clearance_mm",0.24,5,0.2,0.24))


def vertical_parts(wall,radius,clearance):
    rv,rb,_ = vertical_rail(wall,radius)
    jv,jb,_ = vertical_jaw(wall,radius,clearance)
    bv,bb,_ = vertical_bridge(radius)
    return (*paired_parts("Rail",rv,rb),Part("Center Bridge",bv,bb),
            *paired_parts("Jaw",jv,jb),*stock_parts())


def vertical_assembly(wall,radius,clearance):
    mouth = 30.2+wall
    return sum(p.volume for p in vertical_parts(wall,radius,clearance)),(
        (-mouth,-50,-3.2),(mouth,50,18.2)),(
        ((0,0,5),True),((0,0,14.5),True),((0,0,11.5),True),
        ((29,0,17),True),((-29,0,17),True),((0,0,17),False),((0,51,5),False))


def native_assembly(variant):
    """The original definition names, occurrence counts and editable parameters."""
    shared = (("Jaw", 2), ("Wooden Slat", 1), ("Acrylic Character", 1))
    if variant == "side":
        return NativeAssembly("Acrylic Letter Clamp", (("Base Frame", 1), *shared),
                              (("rail_extension_mm", 4, "mm"), ("fillet_radius_mm", 0.2, "mm")))
    if variant == "vertical":
        return NativeAssembly("Vertical Side Dovetail Clamp",
                              (("Rail", 2), ("Center Bridge", 1), *shared),
                              (("side_wall_mm", 5, "mm"), ("fillet_radius_mm", 0.2, "mm"),
                               ("dovetail_side_clearance_mm", 0.24, "mm")))
    if variant == "top":
        return NativeAssembly("Top Dovetail Clamp", (("Base Frame", 1), *shared),
                              (("dovetail_count", 3, ""), ("dovetail_draft_ratio", 0.1, ""),
                               ("dovetail_edge_land_mm", 0.5, "mm")))
    raise ValueError(f"Unknown assembly variant: {variant}")


def cases():
    """Run all part tests, assemblies and separate native persistence scenarios."""
    originals = tuple(original_cases())
    yield from originals
    for case in originals:
        if case.id in ("acrylic_letter/side-assembly",
                       "acrylic_letter/vertical-assembly",
                       "acrylic_letter/top-assembly",
                       "acrylic_letter/top-assembly-loft-pattern"):
            yield replace(case, id=case.id+"-reopen", model_source=case.id,
                          description="Save and reopen the complete assembly, edit one original parameter in the reopened document, then save and reopen the changed assembly.",
                          edits=case.edits[:1],
                          native_assembly=native_assembly(case.id.split('/')[-1].split('-')[0]))
