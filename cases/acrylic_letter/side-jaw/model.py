"""Original side-guide jaw, with the original radius on every prism edge."""
from cbf import Edges, Outline, Parameter, Plane, Sketch

rail_extension_mm = Parameter(4)
fillet_radius_mm = Parameter(0.2)

mouth = 33.2 + rail_extension_mm
face = mouth + 0.2
root = mouth - 3 + 0.2
center = 11
root_half = 2.4 - 0.2 / 3 - 0.2
neck_half = 1.4 - 0.2 / 3 - 0.2

with Sketch(Plane.XZ) as section:
    (
        Outline(root, center - root_half)
        .line_to(face, center - neck_half, name="lower_flank")
        .line_to(face + 3, center - neck_half, name="base")
        .line_to(face + 3, 18.2, name="outer")
        .line_to(28, 18.2, name="lip_top")
        .line_to(28, 16.2, name="lip_tip")
        .line_to(face, 16.2, name="lip_bottom")
        .line_to(face, center + neck_half, name="neck")
        .line_to(root, center + root_half, name="upper_flank")
        .close(name="root")
    )

jaw = section.extrude(54, centered=True)
# CBF has no all-edge selector at this revision (#78). A nine-sided
# prism has nine longitudinal edges and eighteen end edges. Select all
# 27 explicitly in one native fillet; no rounds are omitted.
names = ("lower_flank", "base", "outer", "lip_top", "lip_tip",
         "lip_bottom", "neck", "upper_flank", "root")
model = jaw.fillet(
    fillet_radius_mm,
    *(Edges.between(jaw.face(a), jaw.face(b))
      for a, b in zip(names, names[1:] + names[:1])),
    *(Edges.between(jaw.face(name), cap)
      for name in names for cap in (jaw.top, jaw.bottom)),
)
