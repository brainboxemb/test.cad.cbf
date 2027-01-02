# inclined-clevis

Two inclined ears and communicating bosses repeated by grouped feature mirror.

Source: https://github.com/brainboxemb/catalog.cad.cbpf/blob/6887e68cfef242192f7157feea21afa4c033cdd8/models/basic/inclined_clevis_bracket/verify/verification.md

```python
"""Original inclined clevis with a three-feature mirror on CBF 0.4."""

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
    outline - Circle(d=pin_diameter_mm).at(x=pin_y, y=pin_height_mm)
ear = ear_profile.extrude((fork_width_mm - fork_gap_mm) / 2).move(x=fork_gap_mm / 2)
body = body + ear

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
model = body.mirror([ear, boss, bore], Plane.YZ)
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 19707.97378265769,
    "bounds": [
      [
        -31.0,
        -12,
        0
      ],
      [
        31.0,
        34,
        37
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
        "volume": 19707.97378265768,
        "bounds": [
          [
            -31.0,
            -12.000000000000004,
            0.0
          ],
          [
            31.0,
            34.0,
            37.00000000000001
          ]
        ]
      }
    ],
    "volume": 19707.97378265768,
    "bounds": [
      [
        -31.0,
        -12.000000000000004,
        0.0
      ],
      [
        31.0,
        34.0,
        37.00000000000001
      ]
    ]
  },
  "step_volume": 19707.973752091402,
  "step_fixed_volume": 19707.97365315545,
  "step_integration_error": 2.30736595255275e-12,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 19707.97378265768 / 19707.974 | PASS |
| base_width_mm = 64 mm · [picture](solidcraft/edit-01.png) | 20091.973782657682 / 20091.974 | PASS |
| base_width_mm = 62 mm · [picture](solidcraft/edit-02.png) | 19707.97378265768 / 19707.974 | PASS |
| mount_diameter_mm = 10 mm · [picture](solidcraft/edit-03.png) | 19469.212740984858 / 19469.213 | PASS |
| mount_diameter_mm = 9 mm · [picture](solidcraft/edit-04.png) | 19707.97378265768 / 19707.974 | PASS |
| mount_offset_mm = 23 mm · [picture](solidcraft/edit-05.png) | 19707.97378265768 / 19707.974 | PASS |
| mount_offset_mm = 22.5 mm · [picture](solidcraft/edit-06.png) | 19707.97378265768 / 19707.974 | PASS |
| pin_diameter_mm = 9 mm · [picture](solidcraft/edit-07.png) | 19554.93715935586 / 19554.937 | PASS |
| pin_diameter_mm = 8 mm · [picture](solidcraft/edit-08.png) | 19707.97378265768 / 19707.974 | PASS |
| small_bore_mm = 4 mm · [picture](solidcraft/edit-09.png) | 19496.821776975667 / 19496.822 | PASS |
| small_bore_mm = 3 mm · [picture](solidcraft/edit-10.png) | 19707.97378265768 / 19707.974 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: DOCUMENTED / OPEN

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

Finding: [QF-014-MC](../../findings.md) · documented · raw result: failed

```json
{
  "expected": {
    "volume": 19707.97378265769,
    "bounds": [
      [
        -31.0,
        -12,
        0
      ],
      [
        31.0,
        34,
        37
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
  "problem": "/__w/test.cad.cbf/test.cad.cbf/cases/tutorial_brackets/inclined-clevis/model.py:67: MitCAD cannot repeat the step of /__w/test.cad.cbf/test.cad.cbf/cases/tutorial_brackets/inclined-clevis/model.py:53, because it cannot cut or join that shape at once. Use a shape without a hole or a round edge of its own, and make those as steps.",
  "assertions": [
    "ASSERT FAILED: {'problem': '/__w/test.cad.cbf/test.cad.cbf/cases/tutorial_brackets/inclined-clevis/model.py:67: MitCAD cannot repeat the step of /__w/test.cad.cbf/test.cad.cbf/cases/tutorial_brackets/inclined-clevis/model.py:53, because it cannot cut or join that shape at once. Use a shape without a hole or a round edge of its own, and make those as steps.', 'exception': 'NotSupportedError', 'stage': 'build', 'cbf_error': True, 'traceback': None, 'seconds': 0.048}"
  ]
}
```
