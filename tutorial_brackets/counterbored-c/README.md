# counterbored-c

Slotted base, open C section, mirrored corner cut and through counterbore.

Source: https://github.com/brainboxemb/catalog.cad.cbpf/blob/ce6771a19ff73393581e48b8b827acb6c64c45a0/models/basic/counterbored_c_bracket/verify/verification.md

```python
"""Counterbored C-bracket, with the original negative-Y opening."""

from cbf import Axis, Circle, Counterbore, Outline, Parameter, Plane, Rectangle, Sketch, Slot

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
model = body.hole(jaws.face("upper"), d=bore_diameter_mm,
                  at=(0, front + bore_from_front_mm),
                  head=Counterbore(counterbore_diameter_mm, depth=counterbore_depth_mm))
```

## solidcraft: DOCUMENTED / OPEN

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

Finding: [QF-015-SC](../../findings.md) · documented · raw result: failed

```json
{
  "expected": {
    "volume": 1713669.080356144,
    "bounds": [
      [
        -142.0,
        -72,
        0
      ],
      [
        142.0,
        72,
        120
      ]
    ],
    "solids": 1,
    "error": null,
    "parts": []
  },
  "measured": null,
  "step_volume": null,
  "step_fixed_volume": null,
  "step_integration_error": null,
  "problem": "model.py, line 57: hole needs one flat face, such as plate.top.",
  "assertions": [
    "ASSERT FAILED: {'problem': 'model.py, line 57: hole needs one flat face, such as plate.top.', 'exception': 'InvalidModelError', 'stage': 'build', 'cbf_error': True, 'traceback': None, 'seconds': 0.011}"
  ]
}
```

## mitcad: DOCUMENTED / OPEN

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

Finding: [QF-015-MC](../../findings.md) · documented · raw result: failed

```json
{
  "expected": {
    "volume": 1713669.080356144,
    "bounds": [
      [
        -142.0,
        -72,
        0
      ],
      [
        142.0,
        72,
        120
      ]
    ],
    "solids": 1,
    "error": null,
    "parts": []
  },
  "measured": null,
  "step_volume": null,
  "step_fixed_volume": null,
  "step_integration_error": null,
  "problem": "model.py, line 57: hole needs one flat face, such as plate.top.",
  "assertions": [
    "ASSERT FAILED: {'problem': 'model.py, line 57: hole needs one flat face, such as plate.top.', 'exception': 'InvalidModelError', 'stage': 'build', 'cbf_error': True, 'traceback': None, 'seconds': 0.005}"
  ]
}
```
