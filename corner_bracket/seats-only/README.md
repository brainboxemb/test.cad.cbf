# seats-only

Isolate both revolved seat cuts and native feature patterns before broad-face finishing.

Source: https://github.com/brainboxemb/catalog.cad.cbpf/blob/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/components/corner_bracket/cbpf/corner_bracket.py

```python
"""Diagnostic: same R4 body and four revolved seats, without broad-face finishing."""
from cbf import Axis, Edges, Linear, Outline, Parameter, Plane, Sketch

arm_width_mm = Parameter(24)
arm_height_mm = Parameter(12)
horizontal_arm_length_mm = Parameter(60)
vertical_arm_length_mm = Parameter(60)
outer_corner_chamfer_mm = Parameter(6)
arm_end_chamfer_mm = Parameter(3)
side_edge_chamfer_mm = Parameter(2)
elephant_foot_relief_mm = Parameter(0.6)
inner_corner_size_mm = Parameter(4)
material_thickness_mm = Parameter(12)
bolt_offset_mm = Parameter(12)
bolt_spacing_mm = Parameter(18)
bolt_y_offset_mm = Parameter(0)
bolt_diameter_mm = Parameter(5)
bolt_clearance_mm = Parameter(0.4)
head_diameter_mm = Parameter(10)
head_clearance_mm = Parameter(0.4)
head_recess_mm = Parameter(1)
bolt_hole_edge_relief_mm = Parameter(0.2)

w = arm_height_mm
h = horizontal_arm_length_mm
v = vertical_arm_length_mm
outer = outer_corner_chamfer_mm
end = arm_end_chamfer_mm

# Put the three long-edge bevels in the outline, preserving their named faces.
# The original CBPF selects the faces made by individual chamfer features;
# CBF cannot yet address those features directly (upstream #78).
with Sketch(Plane.XZ) as profile:
    path = (
        Outline(0, 0).line_to(h, 0, name="inner_horizontal")
        .line_to(h, w - end, name="horizontal_tip")
        .line_to(h - end, w, name="horizontal_end_bevel")
        .line_to(-w + outer, w, name="outer_horizontal")
        .line_to(-w, w - outer, name="outer_corner_bevel")
        .line_to(-w, -v + end, name="outer_vertical")
        .line_to(-w + end, -v, name="vertical_end_bevel")
        .line_to(0, -v, name="vertical_tip")
    )
    path.close(name="inner_vertical")

body = profile.extrude(arm_width_mm, centered=True)

body = body.fillet(inner_corner_size_mm,
                   Edges.between(body.face("inner_horizontal"), body.face("inner_vertical")))

# Sketch the complete axial screw-seat section at its own origin.
# A local revolve followed by placement replaces CBPF's offset AxisLine.
first = material_thickness_mm + bolt_offset_mm
bore = (bolt_diameter_mm + bolt_clearance_mm) / 2
head = (head_diameter_mm + head_clearance_mm) / 2
edge = bolt_hole_edge_relief_mm
top = w - head_recess_mm
lower = top - (head - bore)


def seat_tool():
    with Sketch(Plane.XZ) as seat:
        (
            Outline(0, 0).line_to(bore + edge, 0)
            .line_to(bore + edge, edge).line_to(bore, edge)
            .line_to(bore, lower).line_to(head, top)
            .line_to(head, w - edge).line_to(head + edge, w - edge)
            .line_to(head + edge, w).line_to(0, w).close()
        )
    return seat.revolve(Axis.Y)


horizontal = seat_tool().move(x=first, y=bolt_y_offset_mm)
body = body - horizontal
body = body.pattern(horizontal, Linear(2, x=bolt_spacing_mm))

vertical = seat_tool().rotate(y=-90).move(y=bolt_y_offset_mm, z=-first)
body = body - vertical
model = body.pattern(vertical, Linear(2, z=-bolt_spacing_mm))
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 35817.264825052436,
    "bounds": [
      [
        -12,
        -12.0,
        -60
      ],
      [
        60,
        12.0,
        12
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
        "volume": 35817.26482505245,
        "bounds": [
          [
            -12.0,
            -12.0,
            -60.0
          ],
          [
            60.0,
            12.0,
            12.0
          ]
        ]
      }
    ],
    "volume": 35817.26482505245,
    "bounds": [
      [
        -12.0,
        -12.0,
        -60.0
      ],
      [
        60.0,
        12.0,
        12.0
      ]
    ]
  },
  "step_volume": 35817.26482505244,
  "step_fixed_volume": 35817.264825052436,
  "step_integration_error": 6.095349356969094e-15,
  "problem": null,
  "assertions": []
}
```

### Actual native feature pattern targets

```json
{
  "expected": [
    1,
    1
  ],
  "patterns": [
    {
      "command": "solid.pattern.rectangular",
      "features": [
        "Cut 1"
      ],
      "bodies": []
    },
    {
      "command": "solid.pattern.rectangular",
      "features": [
        "Cut 2"
      ],
      "bodies": []
    }
  ],
  "errors": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 35817.26482505245 / 35817.265 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 35817.264825052436,
    "bounds": [
      [
        -12,
        -12.0,
        -60
      ],
      [
        60,
        12.0,
        12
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
        "volume": 35817.26482505244,
        "bounds": [
          [
            -12.0,
            -12.0,
            -60.0
          ],
          [
            60.0,
            12.0,
            12.0
          ]
        ]
      }
    ],
    "volume": 35817.26482505244,
    "bounds": [
      [
        -12.0,
        -12.0,
        -60.0
      ],
      [
        60.0,
        12.0,
        12.0
      ]
    ]
  },
  "step_volume": 35817.26482505126,
  "step_fixed_volume": 35817.26482505116,
  "step_integration_error": 3.3644384710674414e-15,
  "problem": null,
  "assertions": []
}
```

### Actual native feature pattern targets

```json
{
  "expected": [
    1,
    1
  ],
  "patterns": [
    {
      "command": "rectangular_pattern",
      "features": [
        "F7"
      ],
      "bodies": []
    },
    {
      "command": "rectangular_pattern",
      "features": [
        "F11"
      ],
      "bodies": []
    }
  ],
  "errors": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 35817.26482505244 / 35817.265 | PASS |

All local probe coordinates and expected values are in result.json.
