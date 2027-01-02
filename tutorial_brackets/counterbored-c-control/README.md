# counterbored-c-control

Equivalent geometry with a different construction: Slotted base, open C section, mirrored corner cut and through counterbore.

Source: https://github.com/brainboxemb/catalog.cad.cbpf/blob/ce6771a19ff73393581e48b8b827acb6c64c45a0/models/basic/counterbored_c_bracket/verify/verification.md

```python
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
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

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
  "measured": {
    "solids": 1,
    "parts": [
      {
        "volume": 1713669.080356144,
        "bounds": [
          [
            -142.0,
            -72.0,
            0.0
          ],
          [
            142.0,
            72.0,
            120.0
          ]
        ]
      }
    ],
    "volume": 1713669.080356144,
    "bounds": [
      [
        -142.0,
        -72.0,
        0.0
      ],
      [
        142.0,
        72.0,
        120.0
      ]
    ]
  },
  "step_volume": 1713669.0803561446,
  "step_fixed_volume": 1713669.080356144,
  "step_integration_error": 5.725986732728879e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 1713669.080356144 / 1713669.080 | PASS |
| mount_diameter_mm = 44 mm · [picture](solidcraft/edit-01.png) | 1705023.4173734654 / 1705023.417 | PASS |
| mount_diameter_mm = 42 mm · [picture](solidcraft/edit-02.png) | 1713669.080356144 / 1713669.080 | PASS |
| mount_pitch_mm = 202 mm · [picture](solidcraft/edit-03.png) | 1719045.080356144 / 1719045.080 | PASS |
| mount_pitch_mm = 200 mm · [picture](solidcraft/edit-04.png) | 1713669.080356144 / 1713669.080 | PASS |
| bore_diameter_mm = 34 mm · [picture](solidcraft/edit-05.png) | 1707656.0720171728 / 1707656.072 | PASS |
| bore_diameter_mm = 32 mm · [picture](solidcraft/edit-06.png) | 1713669.080356144 / 1713669.080 | PASS |
| counterbore_diameter_mm = 56 mm · [picture](solidcraft/edit-07.png) | 1709867.7532453004 / 1709867.753 | PASS |
| counterbore_diameter_mm = 54 mm · [picture](solidcraft/edit-08.png) | 1713669.080356144 / 1713669.080 | PASS |
| counterbore_depth_mm = 24 mm · [picture](solidcraft/edit-09.png) | 1710697.1337058481 / 1710697.134 | PASS |
| counterbore_depth_mm = 22 mm · [picture](solidcraft/edit-10.png) | 1713669.080356144 / 1713669.080 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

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
  "measured": {
    "solids": 1,
    "parts": [
      {
        "volume": 1713669.0803561439,
        "bounds": [
          [
            -142.0,
            -72.0,
            0.0
          ],
          [
            142.0,
            72.0,
            120.0
          ]
        ]
      }
    ],
    "volume": 1713669.0803561439,
    "bounds": [
      [
        -142.0,
        -72.0,
        0.0
      ],
      [
        142.0,
        72.0,
        120.0
      ]
    ]
  },
  "step_volume": 1713669.080356125,
  "step_fixed_volume": 1713669.0803561085,
  "step_integration_error": 9.580842085437267e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 1713669.0803561439 / 1713669.080 | PASS |
| mount_diameter_mm = 44 mm · [picture](mitcad/edit-01.png) | 1705023.4173734651 / 1705023.417 | PASS |
| mount_diameter_mm = 42 mm · [picture](mitcad/edit-02.png) | 1713669.0803561439 / 1713669.080 | PASS |
| mount_pitch_mm = 202 mm · [picture](mitcad/edit-03.png) | 1719045.0803561436 / 1719045.080 | PASS |
| mount_pitch_mm = 200 mm · [picture](mitcad/edit-04.png) | 1713669.0803561439 / 1713669.080 | PASS |
| bore_diameter_mm = 34 mm · [picture](mitcad/edit-05.png) | 1707656.0720171735 / 1707656.072 | PASS |
| bore_diameter_mm = 32 mm · [picture](mitcad/edit-06.png) | 1713669.0803561439 / 1713669.080 | PASS |
| counterbore_diameter_mm = 56 mm · [picture](mitcad/edit-07.png) | 1709867.7532453001 / 1709867.753 | PASS |
| counterbore_diameter_mm = 54 mm · [picture](mitcad/edit-08.png) | 1713669.0803561439 / 1713669.080 | PASS |
| counterbore_depth_mm = 24 mm · [picture](mitcad/edit-09.png) | 1710697.1337058486 / 1710697.134 | PASS |
| counterbore_depth_mm = 22 mm · [picture](mitcad/edit-10.png) | 1713669.0803561439 / 1713669.080 | PASS |

All local probe coordinates and expected values are in result.json.
