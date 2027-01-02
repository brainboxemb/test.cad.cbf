# fillet-outline

Same complete bracket with a named R4 sketch arc for selective finishing.

Source: https://github.com/brainboxemb/catalog.cad.cbpf/blob/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/components/corner_bracket/cbpf/corner_bracket.py

```python
"""Same target geometry, with a named circular inner-corner segment."""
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
r = inner_corner_size_mm

# Put the three long-edge bevels in the outline, preserving their named faces.
# The original CBPF selects the faces made by individual chamfer features;
# CBF cannot yet address those features directly (upstream #78).
with Sketch(Plane.XZ) as profile:
    path = (
        Outline(r, 0).line_to(h, 0, name="inner_horizontal")
        .line_to(h, w - end, name="horizontal_tip")
        .line_to(h - end, w, name="horizontal_end_bevel")
        .line_to(-w + outer, w, name="outer_horizontal")
        .line_to(-w, w - outer, name="outer_corner_bevel")
        .line_to(-w, -v + end, name="outer_vertical")
        .line_to(-w + end, -v, name="vertical_end_bevel")
        .line_to(0, -v, name="vertical_tip")
    )
    path.line_to(0, -r, name="inner_vertical").arc_to(
        r, 0, through=(r * (1 - 2**-0.5), -r * (1 - 2**-0.5)),
        name="inner_corner").close()

body = profile.extrude(arm_width_mm, centered=True)

# Structural bevels on both broad faces, not on the mounting faces.
outer_faces = (
    "horizontal_tip", "horizontal_end_bevel", "outer_horizontal",
    "outer_corner_bevel", "outer_vertical", "vertical_end_bevel", "vertical_tip",
)
body = body.chamfer(
    side_edge_chamfer_mm,
    *(Edges.between(body.face(name), cap)
      for name in outer_faces for cap in (body.top, body.bottom)),
)

# Select the mounting-face perimeter, including both arm tips and junctions
# against the main bevel. A named profile corner is included explicitly;
# the native R4 alternative requests continuation along its tangent chain.
body = body.chamfer(
    elephant_foot_relief_mm,
    Edges.around(body.face("inner_horizontal")),
    Edges.around(body.face("inner_vertical")),
    Edges.between(body.face("inner_corner"), body.top),
    Edges.between(body.face("inner_corner"), body.bottom),
    tangent_chain=True,
)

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
    "volume": 35136.38448349046,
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
        "volume": 35136.38448349022,
        "bounds": [
          [
            -12.0,
            -12.000000000000005,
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
    "volume": 35136.38448349022,
    "bounds": [
      [
        -12.0,
        -12.000000000000005,
        -60.0
      ],
      [
        60.0,
        12.0,
        12.0
      ]
    ]
  },
  "step_volume": 35136.38448349023,
  "step_fixed_volume": 35136.38448349023,
  "step_integration_error": 2.356087596762272e-15,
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
| As built | 35136.38448349022 / 35136.384 | PASS |
| bolt_spacing_mm = 19 mm · [picture](solidcraft/edit-01.png) | 35136.38448349022 / 35136.384 | PASS |
| bolt_y_offset_mm = 1 mm · [picture](solidcraft/edit-02.png) | 35136.38448349022 / 35136.384 | PASS |
| bolt_offset_mm = 13 mm · [picture](solidcraft/edit-03.png) | 35136.38448349023 / 35136.384 | PASS |
| material_thickness_mm = 13 mm · [picture](solidcraft/edit-04.png) | 35136.38448349023 / 35136.384 | PASS |
| bolt_clearance_mm = 0.5 mm · [picture](solidcraft/edit-05.png) | 35107.14149187304 / 35107.141 | PASS |
| head_clearance_mm = 0.5 mm · [picture](solidcraft/edit-06.png) | 35088.12333714577 / 35088.123 | PASS |
| head_recess_mm = 1.2 mm · [picture](solidcraft/edit-07.png) | 35037.85785468835 / 35037.858 | PASS |
| bolt_hole_edge_relief_mm = 0.25 mm · [picture](solidcraft/edit-08.png) | 35033.14232411531 / 35033.142 | PASS |
| inner_corner_size_mm = 5 mm · [picture](solidcraft/edit-09.png) | 35079.65083414367 / 35079.651 | PASS |
| horizontal_arm_length_mm = 62 mm · [picture](solidcraft/edit-10.png) | 35646.93083414367 / 35646.931 | PASS |
| vertical_arm_length_mm = 63 mm · [picture](solidcraft/edit-11.png) | 36497.850834143646 / 36497.851 | PASS |
| arm_width_mm = 26 mm · [picture](solidcraft/edit-12.png) | 39741.86092597376 / 39741.861 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 35136.38448349046,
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
        "volume": 35136.38448349036,
        "bounds": [
          [
            -12.0,
            -12.000000000000004,
            -60.0
          ],
          [
            60.0,
            12.000000000000002,
            12.000000000000004
          ]
        ]
      }
    ],
    "volume": 35136.38448349036,
    "bounds": [
      [
        -12.0,
        -12.000000000000004,
        -60.0
      ],
      [
        60.0,
        12.000000000000002,
        12.000000000000004
      ]
    ]
  },
  "step_volume": 35136.384483487716,
  "step_fixed_volume": 35136.38448348766,
  "step_integration_error": 2.042295384669124e-15,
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
        "F8"
      ],
      "bodies": []
    },
    {
      "command": "rectangular_pattern",
      "features": [
        "F12"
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
| As built | 35136.38448349036 / 35136.384 | PASS |
| bolt_spacing_mm = 19 mm · [picture](mitcad/edit-01.png) | 35136.38448349035 / 35136.384 | PASS |
| bolt_y_offset_mm = 1 mm · [picture](mitcad/edit-02.png) | 35136.38448349036 / 35136.384 | PASS |
| bolt_offset_mm = 13 mm · [picture](mitcad/edit-03.png) | 35136.384483490365 / 35136.384 | PASS |
| material_thickness_mm = 13 mm · [picture](mitcad/edit-04.png) | 35136.38448349037 / 35136.384 | PASS |
| bolt_clearance_mm = 0.5 mm · [picture](mitcad/edit-05.png) | 35107.14149187319 / 35107.141 | PASS |
| head_clearance_mm = 0.5 mm · [picture](mitcad/edit-06.png) | 35088.12333714593 / 35088.123 | PASS |
| head_recess_mm = 1.2 mm · [picture](mitcad/edit-07.png) | 35037.8578546885 / 35037.858 | PASS |
| bolt_hole_edge_relief_mm = 0.25 mm · [picture](mitcad/edit-08.png) | 35033.142324115455 / 35033.142 | PASS |
| inner_corner_size_mm = 5 mm · [picture](mitcad/edit-09.png) | 35079.65083414386 / 35079.651 | PASS |
| horizontal_arm_length_mm = 62 mm · [picture](mitcad/edit-10.png) | 35646.93083414388 / 35646.931 | PASS |
| vertical_arm_length_mm = 63 mm · [picture](mitcad/edit-11.png) | 36497.85083414386 / 36497.851 | PASS |
| arm_width_mm = 26 mm · [picture](mitcad/edit-12.png) | 39741.86092597397 / 39741.861 | PASS |

All local probe coordinates and expected values are in result.json.
