"""Split Clamp Block tutorial with original construction and named edge selections."""

from cbf import Circle, Edges, Linear, Outline, Parameter, Plane, Rectangular, Sketch, Slot, Type

width_mm = Parameter(140)
height_mm = Parameter(140)
corner_radius_mm = Parameter(20)
bore_diameter_mm = Parameter(90)
split_width_mm = Parameter(8)
depth_mm = Parameter(100)
pad_length_mm = Parameter(48)
pad_width_mm = Parameter(16)
pad_height_mm = Parameter(2)
rib_diameter_mm = Parameter(4)
rib_length_mm = Parameter(40)
lower_rib_from_top_mm = Parameter(62)
rib_count = Parameter(3, Type.COUNT)
rib_pitch_mm = Parameter(10)
front_hole_diameter_mm = Parameter(12)
front_hole_pitch_mm = Parameter(100)
front_hole_depth_mm = Parameter(3)
groove_span_mm = Parameter(56)
groove_line_width_mm = Parameter(1)
groove_bottom_from_top_mm = Parameter(70)
groove_depth_mm = Parameter(3)
groove_corner_radius_mm = Parameter(8)
end_fillet_mm = Parameter(8)
split_fillet_mm = Parameter(2)
bore_fillet_mm = Parameter(2)
pad_fillet_mm = Parameter(1.5)
rib_fillet_mm = Parameter(1.99)
hole_fillet_mm = Parameter(1)
groove_fillet_mm = Parameter(1)

# Name the original contour surfaces needed by the CBF face-pair API.
# Two semicircular arcs describe exactly the original circular bore.
half_width = width_mm / 2
center = height_mm / 2
radius = bore_diameter_mm / 2
half_split = split_width_mm / 2
with Sketch(Plane.XZ) as profile:
    outer = (
        Outline(-half_width, 0)
        .right(width_mm, radius=corner_radius_mm, name="outer_bottom")
        .up(height_mm, radius=corner_radius_mm, name="outer_right")
        .left(width_mm, radius=corner_radius_mm, name="outer_top")
        .close(radius=corner_radius_mm, name="outer_left")
    )
    bore = (
        Outline(radius, center)
        .arc_to(-radius, center, through=(0, center + radius), name="bore_upper")
        .arc_to(radius, center, through=(0, center - radius), name="bore_lower")
        .close()
    )
    slit = (
        Outline(-half_split, 0)
        .right(split_width_mm)
        .up(center, name="slit_right")
        .left(split_width_mm)
        .close(name="slit_left")
    )
    outer - bore - slit
base = profile.extrude(depth_mm, centered=True)

with Sketch(Plane.XY) as pad_profile:
    Slot(pad_length_mm, pad_width_mm)
pad = pad_profile.extrude(pad_height_mm).move(z=height_mm)
body = base + pad

with Sketch(Plane.XZ) as rib_profile:
    Circle(d=rib_diameter_mm).at(
        x=-half_width, y=height_mm - lower_rib_from_top_mm
    ).pattern(Linear(rib_count, y=rib_pitch_mm))
ribs = rib_profile.extrude(rib_length_mm, centered=True)
body = body + ribs

with Sketch(base.top) as hole_profile:
    Circle(d=front_hole_diameter_mm).at(
        x=-front_hole_pitch_mm / 2,
        y=(height_mm - front_hole_pitch_mm) / 2,
    ).pattern(Rectangular(2, 2, x=front_hole_pitch_mm, y=front_hole_pitch_mm))
holes = hole_profile.extrude(-front_hole_depth_mm)
body = (body - holes).mirror(holes, Plane.XZ)

bottom = height_mm - groove_bottom_from_top_mm
top = height_mm + corner_radius_mm
span = groove_span_mm
line = groove_line_width_mm
r = groove_corner_radius_mm
with Sketch(Plane.YZ) as side_profile:
    outside = (
        Outline(-span / 2, bottom)
        .right(span, radius=r, name="outer_bottom")
        .up(top - bottom).left(span).close(radius=r)
    )
    inside = (
        Outline(-span / 2 + line, bottom + line)
        .right(span - 2 * line, radius=r - line, name="inner_bottom")
        .up(top - bottom - 2 * line).left(span - 2 * line)
        .close(radius=r - line)
    )
    outside - inside
groove = side_profile.extrude(groove_depth_mm).move(x=-half_width)
body = body - groove

margin = corner_radius_mm
outside = half_width + margin
inside = half_width - groove_depth_mm
upper = height_mm - groove_depth_mm
r = corner_radius_mm - groove_depth_mm
left_start = bottom + groove_corner_radius_mm
with Sketch(Plane.XZ) as wrap_profile:
    (
        Outline(-outside, left_start)
        .right(outside - inside)
        .up(upper - left_start, radius=r)
        .right(2 * inside, radius=r, name="inner_top")
        .down(upper + margin)
        .right(outside - inside)
        .up(height_mm + 2 * margin)
        .left(2 * outside)
        .close()
    )
wrap = wrap_profile.extrude(line).move(y=span / 2)
body = (body - wrap).mirror(wrap, Plane.XZ)

# Keep the seven finishing operations in the order of the catalog model.
body = body.fillet(
    end_fillet_mm,
    Edges.between(base.top, base.face("outer_top")),
    Edges.between(base.bottom, base.face("outer_top")),
    tangent_chain=True,
)
body = body.fillet(
    split_fillet_mm,
    Edges.between(base.face("outer_bottom"), base.face("slit_left")),
    Edges.between(base.face("outer_bottom"), base.face("slit_right")),
    tangent_chain=True,
)
body = body.fillet(
    bore_fillet_mm,
    Edges.between(base.top, base.face("bore_upper")),
    Edges.between(base.bottom, base.face("bore_upper")),
    tangent_chain=True,
)
body = body.fillet(pad_fillet_mm, Edges.between(pad.top, pad.side))
body = body.fillet(
    rib_fillet_mm,
    Edges.between(ribs.top, ribs.side),
    Edges.between(ribs.bottom, ribs.side),
)
body = body.fillet(
    hole_fillet_mm,
    Edges.between(base.top, holes.side),
    Edges.between(base.bottom, holes.side),
)
model = body.fillet(
    groove_fillet_mm,
    Edges.between(base.face("outer_left"), groove.face("outer_bottom")),
    Edges.between(base.face("outer_left"), groove.face("inner_bottom")),
    tangent_chain=True,
)
