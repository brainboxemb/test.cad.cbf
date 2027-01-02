"""Diagnostic: original native extrusion, R4 fillet and three long-edge bevels."""
from cbf import Edges, Outline, Parameter, Plane, Sketch

arm_width_mm = Parameter(24)
arm_height_mm = Parameter(12)
horizontal_arm_length_mm = Parameter(60)
vertical_arm_length_mm = Parameter(60)
inner_corner_size_mm = Parameter(4)
outer_corner_chamfer_mm = Parameter(6)
arm_end_chamfer_mm = Parameter(3)

with Sketch(Plane.XZ) as profile:
    (
        Outline(0, 0).right(horizontal_arm_length_mm, name="inner_horizontal")
        .up(arm_height_mm, name="horizontal_tip")
        .left(horizontal_arm_length_mm + arm_height_mm, name="outer_horizontal")
        .down(arm_height_mm + vertical_arm_length_mm, name="outer_vertical")
        .right(arm_height_mm, name="vertical_tip").close(name="inner_vertical")
    )

body = profile.extrude(arm_width_mm, centered=True)
body = body.fillet(inner_corner_size_mm,
                   Edges.between(body.face("inner_horizontal"), body.face("inner_vertical")))
body = body.chamfer(outer_corner_chamfer_mm,
                    Edges.between(body.face("outer_horizontal"), body.face("outer_vertical")))
model = body.chamfer(arm_end_chamfer_mm,
                     Edges.between(body.face("horizontal_tip"), body.face("outer_horizontal")),
                     Edges.between(body.face("outer_vertical"), body.face("vertical_tip")))
