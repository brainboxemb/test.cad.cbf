"""Control: form the coaxial hole with two cutting sketches."""

from cbf import Axis, Circle, Outline, Parameter, Plane, Rectangle, Sketch, Slot

ear_radius_mm = Parameter(42)
mount_pitch_mm = Parameter(200)
mount_from_rear_mm = Parameter(72)
mount_diameter_mm = Parameter(42)
ear_thickness_mm = Parameter(32)
depth_mm = Parameter(144)
height_mm = Parameter(120)
slot_depth_mm = Parameter(96)
lower_jaw_height_mm = Parameter(48)
upper_jaw_thickness_mm = Parameter(32)
width_mm = Parameter(116)
rear_bevel_depth_mm = Parameter(20)
rear_bevel_height_mm = Parameter(30)
front_width_mm = Parameter(66)
front_bevel_depth_mm = Parameter(35)
bore_from_front_mm = Parameter(42)
bore_diameter_mm = Parameter(32)
counterbore_diameter_mm = Parameter(54)
counterbore_depth_mm = Parameter(22)

center_y = depth_mm / 2 - mount_from_rear_mm
with Sketch(Plane.XY) as plate:
    hole = Circle(d=mount_diameter_mm).at(x=mount_pitch_mm / 2, y=center_y)
    Slot(mount_pitch_mm + 2 * ear_radius_mm, 2 * ear_radius_mm).at(y=center_y) - hole - hole.mirror(Axis.Y)
body = plate.extrude(ear_thickness_mm)

# Name the top edge of the outer rectangle so the later native hole has a face.
front = -depth_mm / 2
rear = depth_mm / 2
gap = height_mm - lower_jaw_height_mm - upper_jaw_thickness_mm
with Sketch(Plane.YZ) as section:
    outer = (Outline(front, 0).line_to(rear, 0)
             .line_to(rear, height_mm)
             .line_to(front, height_mm, name="upper")
             .close())
    outer - Rectangle(slot_depth_mm, gap).at(
        x=front + slot_depth_mm / 2, y=lower_jaw_height_mm + gap / 2)
jaws = section.extrude(width_mm, centered=True)
body = body + jaws

# CBF 0.4 has equal-distance chamfer only. Preserve the unequal bevel
# geometry with a triangular cutting sketch rather than change the target.
with Sketch(Plane.YZ) as rear_bevel:
    (Outline(rear, height_mm).line_to(rear - rear_bevel_depth_mm, height_mm)
     .line_to(rear, height_mm - rear_bevel_height_mm).close())
body = body - rear_bevel.extrude(width_mm, centered=True)

with Sketch(Plane.XY) as corners:
    triangle = (Outline(width_mm / 2, front + front_bevel_depth_mm)
                .line_to(width_mm / 2, front).line_to(front_width_mm / 2, front).close())
    triangle.mirror(Axis.Y)
body = body - corners.extrude(-upper_jaw_thickness_mm).move(z=height_mm)
# Preserve the same bore and recess without a named-face Hole operation.
with Sketch(Plane.XY) as bore:
    Circle(d=bore_diameter_mm).at(y=front + bore_from_front_mm)
body = body - bore.extrude(height_mm)
with Sketch(Plane.XY) as recess:
    Circle(d=counterbore_diameter_mm).at(y=front + bore_from_front_mm)
model = body - recess.extrude(-counterbore_depth_mm).move(z=height_mm)
