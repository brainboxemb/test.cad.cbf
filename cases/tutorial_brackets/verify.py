"""Independent catalog geometry for the two tutorial brackets.

---
rules: [SKETCH-01, EXTRUDE-01, MIRROR-01, MIRROR-05, HOLE-01, PARAMETER-01]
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
