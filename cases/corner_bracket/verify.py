"""Original catalog requirements for the complete corner bracket and its stages.

---
rules: [FACE-01, EDGE-04, EDGE-06, CHAMFER-01, FILLET-01, REVOLVE-01, PATTERN-07, PARAMETER-01]
"""
from math import hypot, pi, sqrt

from cases.spec import Case, Edit

SOURCE = "https://github.com/brainboxemb/catalog.cad.cbpf/blob/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/components/corner_bracket/cbpf/corner_bracket.py"
VOLUMES = {"fillet": 35136.38448349045, "sharp": 35053.328422281185, "chamfer": 35246.196661245405}
NOMINAL = {
    "arm_width_mm": 24, "arm_height_mm": 12,
    "horizontal_arm_length_mm": 60, "vertical_arm_length_mm": 60,
    "outer_corner_chamfer_mm": 6, "arm_end_chamfer_mm": 3,
    "side_edge_chamfer_mm": 2, "elephant_foot_relief_mm": 0.6,
    "inner_corner_size_mm": 4, "material_thickness_mm": 12,
    "bolt_offset_mm": 12, "bolt_spacing_mm": 18, "bolt_y_offset_mm": 0,
    "bolt_diameter_mm": 5, "bolt_clearance_mm": 0.4,
    "head_diameter_mm": 10, "head_clearance_mm": 0.4,
    "head_recess_mm": 1, "bolt_hole_edge_relief_mm": 0.2,
}


def seat_dimensions(p):
    """The original four seats: small rim reliefs, bore, cone and head recess."""
    bore = (p["bolt_diameter_mm"] + p["bolt_clearance_mm"]) / 2
    head = (p["head_diameter_mm"] + p["head_clearance_mm"]) / 2
    edge = p["bolt_hole_edge_relief_mm"]
    top = p["arm_height_mm"] - p["head_recess_mm"]
    return bore, head, edge, top - (head - bore), top


def seat_volume(p):
    """Exact cylinder and conical-frustum volume for all four seats."""
    bore, head, edge, lower, top = seat_dimensions(p)
    w = p["arm_height_mm"]
    cylinders = (bore**2 * (lower - edge) + (bore + edge)**2 * edge
                 + head**2 * (w - top - edge) + (head + edge)**2 * edge)
    frustum = (head - bore) * (bore**2 + bore * head + head**2) / 3
    return 4 * pi * (cylinders + frustum)


def inner_volume(p, variant):
    """Catalog analytic inner-corner contribution, including print relief."""
    if variant == "sharp":
        return 0
    w, r, relief = (p[name] for name in ("arm_width_mm", "inner_corner_size_mm",
                                         "elephant_foot_relief_mm"))
    if variant == "fillet":
        return (1 - pi/4) * (w*r*r + 2*r*relief**2 + 2*relief**3/3)
    factor = 2 - sqrt(2)
    return w*r*r/2 + r*factor*relief**2 + factor**2*relief**3/3


def full_volume(p, variant):
    """Original catalog formula for cumulative parameter edits."""
    n = NOMINAL
    w, width, side, relief = (n[key] for key in ("arm_height_mm", "arm_width_mm",
                                               "side_edge_chamfer_mm", "elephant_foot_relief_mm"))
    length = p["horizontal_arm_length_mm"] + p["vertical_arm_length_mm"]
    length_delta = (length - 120) * (width*w - side**2 - relief**2)
    area = ((length+w)*w - n["outer_corner_chamfer_mm"]**2/2
            - n["arm_end_chamfer_mm"]**2 - relief**2)
    width_delta = (p["arm_width_mm"] - width) * area
    return (VOLUMES[variant] + length_delta + width_delta
            + inner_volume(p, variant) - inner_volume(n, variant)
            - seat_volume(p) + seat_volume(n))


def expectations(p, variant="fillet", stage="full"):
    """Check all four seats, inside corner, outer bevels, and print relief.

    Probes intentionally avoid exact surface coordinates and intersections.
    The original catalog volume is retained even if the CBF port differs.
    """
    w = p["arm_height_mm"]
    half = p["arm_width_mm"]/2
    h, v = p["horizontal_arm_length_mm"], p["vertical_arm_length_mm"]
    outer, end = p["outer_corner_chamfer_mm"], p["arm_end_chamfer_mm"]
    r = p["inner_corner_size_mm"]
    bore, head, edge, lower, top = seat_dimensions(p)
    offset = p["bolt_y_offset_mm"]
    first = p["material_thickness_mm"] + p["bolt_offset_mm"]
    probes = {}

    def add(xyz, inside):
        if xyz in probes and probes[xyz] != inside:
            raise ValueError(f"Conflicting probe at {xyz}")
        probes[xyz] = inside

    # Check the matching horizontal and vertical arm cross-sections.
    if stage != "profile":
        for position in (first, first+p["bolt_spacing_mm"]):
            for depth, radius in (
                (edge/2, bore+edge), ((edge+lower)/2, bore),
                ((lower+top)/2, (bore+head)/2),
                ((top+w-edge)/2, head), (w-edge/2, head+edge),
            ):
                for dy in (0, radius-0.07, radius+0.07):
                    material = dy > radius
                    add((position, offset+dy, depth), material)
                    add((-depth, offset+dy, -position), material)
                # The transverse radius is checked too, not just one section.
                add((position+radius-0.07, offset, depth), False)
                add((-depth, offset, -position-radius-0.07), True)
            # Material around the head and the gap between the two seats.
            add((position, offset+head+1, 10.5), True)
            add((-10.5, offset+head+1, -position), True)

    for z in (-0.25*r, -0.75*r, -r-1):
        boundary = 0
        if z >= -r and variant == "fillet":
            boundary = r-sqrt(r*r-(z+r)**2)
        elif z >= -r and variant == "chamfer":
            boundary = r+z
        add((boundary-0.12, 0, z), True)
        add((boundary+0.12, 0, z), False)

    # Long-edge structural bevels at the outer corner and both ends.
    add((-w+0.4, 0, w-0.4), False)
    add((-w+outer+0.5, 0, w-0.4), True)
    add((h-0.4, 0, w-0.4), False)
    add((-w+0.4, 0, -v+0.4), False)
    add((h-1, 0, w-end-1), True)
    add((-w+end+1, 0, -v+1), True)
    add((h+1, 0, w/2), False)
    add((-w/2, half+1, -v/2), False)
    add((10, 0, w/2), True)
    add((-w/2, 0, -10), True)
    add((10, 0, -1), False)

    if stage == "full":
        # At mid-arm, the outer 2 mm bevel and inner 0.6 mm relief
        # are different. Check both sides of both features on both arms.
        for sign in (-1, 1):
            for y, depth, material in (
                (half-0.4, w-0.4, False),
                (half-0.4, w-2.2, True),
                (half-0.1, 0.1, False),
                (half-0.1, 0.8, True),
            ):
                add((10, sign*y, depth), material)
                add((-depth, sign*y, -10), material)
        volume = full_volume(p, variant)
    else:
        area = (h+v+w)*w - outer**2/2 - end**2
        volume = half*2*(area + (1-pi/4)*r*r)
        if stage == "seats":
            volume -= seat_volume(p)
    return volume, ((-w,-half,-v),(h,half,w)), tuple(probes.items())


def parameter_sequence(variant, direct=False):
    """Use the original independent catalog sequences and expected volumes."""
    p = NOMINAL.copy()
    changes = (("bolt_diameter_mm",5.5), ("head_diameter_mm",10.5)) if direct else (
        ("bolt_spacing_mm",19), ("bolt_y_offset_mm",1),
        ("bolt_offset_mm",13), ("material_thickness_mm",13),
        ("bolt_clearance_mm",0.5), ("head_clearance_mm",0.5),
        ("head_recess_mm",1.2), ("bolt_hole_edge_relief_mm",0.25),
        ("inner_corner_size_mm",5), ("horizontal_arm_length_mm",62),
        ("vertical_arm_length_mm",63), ("arm_width_mm",26),
    )
    for name,value in changes:
        if variant == "sharp" and name == "inner_corner_size_mm":
            continue
        p[name] = value
        yield Edit(name,f"{value} mm",*expectations(p,variant),tolerance=0.01)


def cases():
    """Qualify the original variants and separate fresh-document diameter edits."""
    for name,variant,description in (
        ("fillet","fillet","Complete R4 bracket, native inner fillet, structural and print relief bevels, four stepped seats."),
        ("fillet-outline","fillet","Same complete bracket with a named R4 sketch arc for selective finishing."),
        ("sharp","sharp","Complete sharp-corner catalog variant."),
        ("chamfer","chamfer","Complete 4 mm inner-chamfer catalog variant."),
    ):
        yield Case("corner_bracket/"+name, description, *expectations(NOMINAL,variant),
                   origin=SOURCE, solids=1, tolerance=0.01,feature_steps=(1,1),
                   edits=tuple(parameter_sequence(variant)))
    for variant in ("fillet","sharp","chamfer"):
        yield Case("corner_bracket/"+variant+"-diameters",
                   "Independent fresh nominal design: change bolt and head diameters, save and reopen the edited native document.",
                   *expectations(NOMINAL,variant),origin=SOURCE,solids=1,tolerance=0.01,
                   feature_steps=(1,1),edits=tuple(parameter_sequence(variant,direct=True)),
                   model_source="corner_bracket/"+variant)
    for name,stage,description in (
        ("native-profile-stage","profile","Original extrusion, inner fillet and three native long-edge chamfers; no seats or broad-face bevels."),
        ("seats-only","seats","Isolate both revolved seat cuts and native feature patterns before broad-face finishing."),
    ):
        yield Case("corner_bracket/"+name,description,*expectations(NOMINAL,stage=stage),
                   origin=SOURCE,solids=1,tolerance=0.01,
                   feature_steps=(1,1) if stage=="seats" else ())
    for variant in ("sharp","chamfer"):
        yield Case("corner_bracket/"+variant+"-selective-relief",
                   "Diagnostic alternative: choose only original face pairs for print relief, not the entire mounting-face perimeter. Full catalog target remains unchanged.",
                   *expectations(NOMINAL,variant),origin=SOURCE,solids=1,tolerance=0.01,
                   feature_steps=(1,1))
