"""Check original acrylic clamp subparts against catalog and analytic references.

---
rules: [FILLET-01, EDGE-04, CUT-01, FACE-01, PARAMETER-01]
"""
from math import sqrt

from cases.spec import Case, Edit, Part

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


def cases():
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
