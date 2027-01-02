"""Control: mirror the pin bore as its own cut instead of a hole in the ear."""

from cbf import Axis, Circle, Outline, Parameter, Plane, Rectangle, Sketch, cadmath

base_width_mm = Parameter(62)
base_depth_mm = Parameter(24)
base_height_mm = Parameter(8)
mount_offset_mm = Parameter(22.5)
mount_diameter_mm = Parameter(9)
shoulder_height_mm = Parameter(14)
pin_to_front_mm = Parameter(36)
pin_height_mm = Parameter(27)
head_radius_mm = Parameter(10)
pin_diameter_mm = Parameter(8)
fork_gap_mm = Parameter(16)
fork_width_mm = Parameter(28)
boss_diameter_mm = Parameter(6)
boss_start_mm = Parameter(13)
boss_end_mm = Parameter(24)
small_bore_mm = Parameter(3)


def tangent(y, z, side):
    """Tangent point on the rounded head in pin-relative coordinates."""
    u = y / head_radius_mm
    v = (z - pin_height_mm) / head_radius_mm
    length_squared = u * u + v * v
    t = cadmath.sqrt(length_squared - 1)
    return (head_radius_mm * (u - side * v * t) / length_squared,
            pin_height_mm + head_radius_mm * (v + side * u * t) / length_squared)


with Sketch(Plane.XY) as plate:
    circle = Circle(d=mount_diameter_mm).at(x=mount_offset_mm)
    Rectangle(base_width_mm, base_depth_mm) - circle - circle.mirror(Axis.Y)
body = plate.extrude(base_height_mm)

pin_y = pin_to_front_mm - base_depth_mm / 2
base_start = pin_to_front_mm - base_depth_mm
lower = tangent(base_start, base_height_mm, -1)
upper = tangent(pin_to_front_mm, shoulder_height_mm, 1)
with Sketch(Plane.YZ) as ear_profile:
    outline = (
        Outline(pin_y - pin_to_front_mm, base_height_mm)
        .line_to(pin_y - pin_to_front_mm, shoulder_height_mm)
        .line_to(pin_y - upper[0], upper[1])
        .arc_to(pin_y - lower[0], lower[1],
                through=(pin_y + head_radius_mm, pin_height_mm))
        .line_to(pin_y - base_start, base_height_mm).close()
    )
ear = ear_profile.extrude((fork_width_mm - fork_gap_mm) / 2).move(x=fork_gap_mm / 2)
body = body + ear

with Sketch(Plane.YZ) as pin_profile:
    Circle(d=pin_diameter_mm).at(x=pin_y, y=pin_height_mm)
pin_cut = pin_profile.extrude((fork_width_mm - fork_gap_mm) / 2).move(
    x=fork_gap_mm / 2)
body = body - pin_cut

ear_center = (fork_width_mm + fork_gap_mm) / 4
with Sketch(Plane.XZ) as boss_profile:
    Circle(d=boss_diameter_mm).at(x=ear_center, y=pin_height_mm)
boss = boss_profile.extrude(boss_start_mm - boss_end_mm).move(
    y=boss_start_mm - base_depth_mm / 2)
body = body + boss

with Sketch(Plane.XZ) as bore_profile:
    Circle(d=small_bore_mm).at(x=ear_center, y=pin_height_mm)
bore = bore_profile.extrude(boss_start_mm - pin_to_front_mm).move(
    y=boss_start_mm - base_depth_mm / 2)
body = body - bore
model = body.mirror([ear, pin_cut, boss, bore], Plane.YZ)
