"""Independent catalog geometry for the tutorial parts.

---
rules: [SKETCH-01, EXTRUDE-01, MIRROR-01, MIRROR-05, HOLE-01, PARAMETER-01, FILLET-01, SKETCH-05]
"""
from math import pi

from cases.spec import Case, Edit

CLEVIS = "https://github.com/brainboxemb/catalog.cad.cbpf/blob/6887e68cfef242192f7157feea21afa4c033cdd8/models/basic/inclined_clevis_bracket/verify/verification.md"
CBRACKET = "https://github.com/brainboxemb/catalog.cad.cbpf/blob/ce6771a19ff73393581e48b8b827acb6c64c45a0/models/basic/counterbored_c_bracket/verify/verification.md"


def clevis(width=62, mount=9, offset=22.5, pin=8, bore=3):
    """Retain the catalog analytic volume and original individual edit deltas."""
    volume = 19707.97378265769 + (width - 62) * 24 * 8
    volume -= 2 * pi * ((mount / 2)**2 - 4.5**2) * 8
    if pin == 9:
        volume -= 153.0366233018
    if bore == 4:
        volume -= 211.1520056820
    points = [((0, 0, 4), True), ((0, 24, 34), False),
              ((0, -13, 4), False), ((0, 0, 40), False)]
    for sign in (-1, 1):
        cx = sign * offset
        ex = sign * 11
        points.extend([
            ((cx, 0, 4), False), ((cx, mount/2 + 0.5, 4), True),
            ((cx, mount/2 - 0.5, 4), False),
            ((ex, 24, 27), False), ((ex, 24, 27 + pin/2 + 0.5), True),
            ((ex, 24, 27 + pin/2 - 0.5), False),
            ((ex, 24, 34), True), ((ex, 2, 27), False),
            ((ex, 2, 27 + bore/2 + 0.3), True),
            ((ex, 2, 27 + bore/2 - 0.3), False),
        ])
    return volume, ((-width/2,-12,0),(width/2,34,37)), tuple(points)


def cbracket(pitch=200, mount=42, bore=32, head=54, recess=22):
    """Calculate area of the side section, ears, chamfers and coaxial drilling."""
    volume = 13140 * 116 - 28000
    volume += 2 * ((pitch/2 - 58)*84 + pi*42**2/2 - pi*(mount/2)**2)*32
    volume -= pi*(bore/2)**2*80 + pi*((head/2)**2-(bore/2)**2)*recess
    points = [((0, 0, 68), False), ((0, 50, 68), True),
              ((50, -68, 110), False), ((30, -68, 110), True),
              ((0, 70, 115), False), ((0, 55, 95), True),
              ((0, -30, 20), False), ((0, -30, 110), False),
              ((0, -30, 92), False), ((0, -30, 68), False)]
    for sign in (-1, 1):
        x = sign * pitch/2
        points.extend([((x,0,16),False),((x,mount/2+1,16),True),
                       ((x,mount/2-1,16),False)])
        for z, radius in ((20,bore/2),(89,bore/2),(119,head/2)):
            points.extend([((sign*(radius-0.5),-30,z),False),
                           ((sign*(radius+0.5),-30,z),True)])
    # Sample immediately above and below the counterbore floor.
    for z, present in ((120-recess-0.5,True),(120-recess+0.5,False)):
        points.append((((bore+head)/4,-30,z),present))
    return volume, ((-pitch/2-42,-72,0),(pitch/2+42,72,120)), tuple(points)


def cases():
    """Each edit returns to nominal before the next original catalog edit."""
    for name, description, oracle, origin, edits in (
        ("inclined-clevis", "Two inclined ears and communicating bosses repeated by grouped feature mirror.",
         clevis, CLEVIS, (("base_width_mm",64,62,"width"),("mount_diameter_mm",10,9,"mount"),
                          ("mount_offset_mm",23,22.5,"offset"),("pin_diameter_mm",9,8,"pin"),
                          ("small_bore_mm",4,3,"bore"))),
        ("counterbored-c", "Slotted base, open C section, mirrored corner cut and through counterbore.",
         cbracket, CBRACKET, (("mount_diameter_mm",44,42,"mount"),("mount_pitch_mm",202,200,"pitch"),
                             ("bore_diameter_mm",34,32,"bore"),("counterbore_diameter_mm",56,54,"head"),
                             ("counterbore_depth_mm",24,22,"recess"))),
    ):
        changes = []
        for parameter, changed, nominal, key in edits:
            changes.append(Edit(parameter, f"{changed} mm", *oracle(**{key:changed}), tolerance=0.01))
            changes.append(Edit(parameter, f"{nominal} mm", *oracle(), tolerance=0.01))
        yield Case("tutorial_brackets/"+name, description, *oracle(), origin=origin,
                   solids=1, tolerance=0.01, edits=tuple(changes))
        yield Case("tutorial_brackets/"+name+"-control",
                   "Equivalent geometry with a different construction: "+description,
                   *oracle(), origin=origin, solids=1, tolerance=0.01, edits=tuple(changes))


    yield split_clamp_case()
    yield split_clamp_case(fixed_count=True)


CLAMP = "https://github.com/brainboxemb/catalog.cad.cbpf/blob/43d3852c03816ca9e5d5a1cfe9202ad470f85de4/models/basic/split_clamp_block/verify/verification.md"
CLAMP_VOLUME = 1251673.9786191923
CLAMP_EDITS = (
    ("pad_height_mm", 3, 2, 1252387.0405490699),
    ("rib_diameter_mm", 6, 4, 1252600.4372193487),
    ("split_width_mm", 10, 8, 1246693.3719407585),
    ("front_hole_diameter_mm", 14, 12, 1250683.0146464189),
    ("front_hole_depth_mm", 4, 3, 1250769.1999349585),
    ("rib_pitch_mm", 12, 10, 1251673.9786194393),
    ("front_hole_pitch_mm", 96, 100, CLAMP_VOLUME),
    ("groove_span_mm", 60, 56, 1251660.261804499),
    ("groove_depth_mm", 4, 3, 1250998.592960225),
)


def clamp_geometry(volume=CLAMP_VOLUME, **edits):
    """Use catalog reference volumes and independent material locations."""
    pad_height = edits.get("pad_height_mm", 2)
    rib_radius = edits.get("rib_diameter_mm", 4) / 2
    rib_pitch = edits.get("rib_pitch_mm", 10)
    rib_count = edits.get("rib_count", 3)
    split = edits.get("split_width_mm", 8)
    hole_radius = edits.get("front_hole_diameter_mm", 12) / 2
    hole_depth = edits.get("front_hole_depth_mm", 3)
    hole_pitch = edits.get("front_hole_pitch_mm", 100)
    groove_span = edits.get("groove_span_mm", 56)
    groove_depth = edits.get("groove_depth_mm", 3)
    points = [
        ((0, 0, 70), False),
        ((0, 0, 5), False),
        ((split / 2 + 2, 0, 5), True),
        ((0, 0, 117), True),
        ((0, 0, 140 + pad_height / 2), True),
        ((0, 9, 140 + pad_height / 2), False),
        ((-69, 0, 70.5), False),
        ((-70 + groove_depth + 1, 0, 70.5), True),
        ((-69, 0, 67), True),
    ]
    for index in range(rib_count):
        z = 78 + index * rib_pitch
        points.extend([
            ((-70-rib_radius/2, 0, z), True),
            ((-70-rib_radius-0.25, 0, z), False),
            ((-70-rib_radius/2, 21, z), False),
        ])
        for sign in (-1, 1):
            # The outer edge at each rib end must actually be rounded.
            points.append(((-70-rib_radius+0.1, sign*19.8, z), False))
    for sign in (-1, 1):
        for x in (-hole_pitch/2, hole_pitch/2):
            for z in ((140-hole_pitch)/2, (140+hole_pitch)/2):
                points.extend([
                    ((x, sign*(50-hole_depth/2), z), False),
                    ((x, sign*(50-hole_depth-0.5), z), True),
                    ((x+hole_radius+2, sign*(50-hole_depth/2), z), True),
                    ((x+hole_radius+0.2, sign*49.8, z), False),
                ])
        points.extend([
            ((35, sign*(groove_span/2-0.5), 139), False),
            ((35, sign*(groove_span/2-0.5), 140-groove_depth-1), True),
            ((35, sign*(groove_span/2-3), 139), True),
        ])
    return volume, ((-70-rib_radius, -50, 0), (70, 50, 140+pad_height)), tuple(points)


def split_clamp_case(fixed_count=False):
    """Require the catalog finishing geometry and all saved edits, without waivers."""
    edits = []
    for parameter, changed, nominal, volume in CLAMP_EDITS:
        edits.append(Edit(parameter, f"{changed} mm",
                          *clamp_geometry(volume, **{parameter: changed}), tolerance=0.05))
        edits.append(Edit(parameter, f"{nominal} mm", *clamp_geometry(), tolerance=0.05))
    # Independent half-cylinder volume less the two rounded ends. A convex
    # quarter-round removes area A and has radial first moment M.
    a, r, length = 1.99, 2, 40
    area = a*a*(1-pi/4)
    moment = a**3*(5/6-pi/4)
    rib_volume = pi*r*r*length/2 - 2*pi*(r*area-moment)
    for count in (() if fixed_count else (2, 4)):
        edits.append(Edit("rib_count", str(count),
                          *clamp_geometry(CLAMP_VOLUME+(count-3)*rib_volume,
                                          rib_count=count), tolerance=0.05))
        edits.append(Edit("rib_count", "3", *clamp_geometry(), tolerance=0.05))
    return Case("tutorial_brackets/split-clamp-block" + ("-fixed-count" if fixed_count else ""),
                ("Fixed-three-rib control: " if fixed_count else "Original: ") +
                "split block, patterned ribs, mirrored blind cuts and seven fillet groups.",
                *clamp_geometry(), origin=CLAMP, solids=1, tolerance=0.05, edits=tuple(edits))
