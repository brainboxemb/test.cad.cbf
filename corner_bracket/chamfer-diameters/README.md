# chamfer-diameters

Independent fresh nominal design: change bolt and head diameters, save and reopen the edited native document.

Source: https://github.com/brainboxemb/catalog.cad.cbpf/blob/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/components/corner_bracket/cbpf/corner_bracket.py

```python
"""Full catalog corner bracket, named 4 mm inner bevel in the profile."""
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
    path.line_to(0, -r, name="inner_vertical").close(name="inner_corner")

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
    tangent_chain=False,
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

## solidcraft: FAIL

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 35246.19666124541,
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
        "volume": 35251.964593705416,
        "bounds": [
          [
            -12.0,
            -12.000000000000004,
            -60.0
          ],
          [
            60.0,
            12.000000000000002,
            12.0
          ]
        ]
      }
    ],
    "volume": 35251.964593705416,
    "bounds": [
      [
        -12.0,
        -12.000000000000004,
        -60.0
      ],
      [
        60.0,
        12.000000000000002,
        12.0
      ]
    ]
  },
  "step_volume": 35251.964593705416,
  "step_fixed_volume": 35251.96459370542,
  "step_integration_error": 4.212255544721638e-15,
  "problem": "nominal-reopened: native volume: 35251.964594, expected 35246.196661\nnominal-reopened: STEP volume: 35251.964594, expected 35246.196661\nas built: native volume: 35251.964594, expected 35246.196661; STEP volume: 35251.964594, expected 35246.196661\nbolt_diameter_mm=5.5 mm: native volume: 35098.586804, expected 35092.818872; STEP volume: 35098.586804, expected 35092.818872\nhead_diameter_mm=10.5 mm: native volume: 35003.119040, expected 34997.351107; STEP volume: 35003.119040, expected 34997.351107\nedited-reopened: native volume: 35003.119040, expected 34997.351107\nedited-reopened: STEP volume: 35003.119040, expected 34997.351107",
  "assertions": [
    "ASSERT FAILED: nominal-reopened: native volume: 35251.964594, expected 35246.196661\nnominal-reopened: STEP volume: 35251.964594, expected 35246.196661\nas built: native volume: 35251.964594, expected 35246.196661; STEP volume: 35251.964594, expected 35246.196661\nbolt_diameter_mm=5.5 mm: native volume: 35098.586804, expected 35092.818872; STEP volume: 35098.586804, expected 35092.818872\nhead_diameter_mm=10.5 mm: native volume: 35003.119040, expected 34997.351107; STEP volume: 35003.119040, expected 34997.351107\nedited-reopened: native volume: 35003.119040, expected 34997.351107\nedited-reopened: STEP volume: 35003.119040, expected 34997.351107"
  ]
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
| As built | 35251.964593705416 / 35246.197 | native volume: 35251.964594, expected 35246.196661; STEP volume: 35251.964594, expected 35246.196661 |
| bolt_diameter_mm = 5.5 mm · [picture](solidcraft/edit-01.png) | 35098.586804369384 / 35092.819 | native volume: 35098.586804, expected 35092.818872; STEP volume: 35098.586804, expected 35092.818872 |
| head_diameter_mm = 10.5 mm · [picture](solidcraft/edit-02.png) | 35003.11903961455 / 34997.351 | native volume: 35003.119040, expected 34997.351107; STEP volume: 35003.119040, expected 34997.351107 |

All local probe coordinates and expected values are in result.json.

### Native save and reopen

```json
[
  {
    "state": "nominal-reopened",
    "file": "nominal-reopened.sc",
    "bytes": 140668,
    "measured": {
      "solids": 1,
      "parts": [
        {
          "volume": 35251.964593705416,
          "bounds": [
            [
              -12.0,
              -12.000000000000004,
              -60.0
            ],
            [
              60.0,
              12.000000000000002,
              12.0
            ]
          ]
        }
      ],
      "volume": 35251.964593705416,
      "bounds": [
        [
          -12.0,
          -12.000000000000004,
          -60.0
        ],
        [
          60.0,
          12.000000000000002,
          12.0
        ]
      ]
    },
    "step_volume": 35251.964593705416,
    "step_fixed_volume": 35251.96459370542,
    "step_integration_error": 4.212255544721638e-15,
    "step_solids": 1,
    "points": [
      {
        "point": [
          24,
          0,
          0.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -0.1,
          0,
          -24
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          24,
          2.8300000000000005,
          0.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -0.1,
          2.8300000000000005,
          -24
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          24,
          2.97,
          0.1
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -0.1,
          2.97,
          -24
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          26.83,
          0,
          0.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -0.1,
          0,
          -26.97
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          24,
          0,
          4.35
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -4.35,
          0,
          -24
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          24,
          2.6300000000000003,
          4.35
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -4.35,
          2.6300000000000003,
          -24
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          24,
          2.77,
          4.35
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -4.35,
          2.77,
          -24
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          26.63,
          0,
          4.35
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -4.35,
          0,
          -26.77
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          24,
          0,
          9.75
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -9.75,
          0,
          -24
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          24,
          3.8800000000000003,
          9.75
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -9.75,
          3.8800000000000003,
          -24
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          24,
          4.0200000000000005,
          9.75
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -9.75,
          4.0200000000000005,
          -24
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          27.88,
          0,
          9.75
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -9.75,
          0,
          -28.02
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          24,
          0,
          11.4
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.4,
          0,
          -24
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          24,
          5.13,
          11.4
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.4,
          5.13,
          -24
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          24,
          5.2700000000000005,
          11.4
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -11.4,
          5.2700000000000005,
          -24
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          29.13,
          0,
          11.4
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.4,
          0,
          -29.27
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          24,
          0,
          11.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.9,
          0,
          -24
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          24,
          5.33,
          11.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.9,
          5.33,
          -24
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          24,
          5.470000000000001,
          11.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -11.9,
          5.470000000000001,
          -24
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          29.33,
          0,
          11.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.9,
          0,
          -29.47
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          24,
          6.2,
          10.5
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -10.5,
          6.2,
          -24
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          42,
          0,
          0.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -0.1,
          0,
          -42
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          42,
          2.8300000000000005,
          0.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -0.1,
          2.8300000000000005,
          -42
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          42,
          2.97,
          0.1
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -0.1,
          2.97,
          -42
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          44.83,
          0,
          0.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -0.1,
          0,
          -44.97
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          42,
          0,
          4.35
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -4.35,
          0,
          -42
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          42,
          2.6300000000000003,
          4.35
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -4.35,
          2.6300000000000003,
          -42
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          42,
          2.77,
          4.35
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -4.35,
          2.77,
          -42
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          44.63,
          0,
          4.35
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -4.35,
          0,
          -44.77
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          42,
          0,
          9.75
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -9.75,
          0,
          -42
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          42,
          3.8800000000000003,
          9.75
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -9.75,
          3.8800000000000003,
          -42
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          42,
          4.0200000000000005,
          9.75
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -9.75,
          4.0200000000000005,
          -42
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          45.88,
          0,
          9.75
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -9.75,
          0,
          -46.02
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          42,
          0,
          11.4
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.4,
          0,
          -42
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          42,
          5.13,
          11.4
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.4,
          5.13,
          -42
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          42,
          5.2700000000000005,
          11.4
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -11.4,
          5.2700000000000005,
          -42
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          47.13,
          0,
          11.4
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.4,
          0,
          -47.27
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          42,
          0,
          11.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.9,
          0,
          -42
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          42,
          5.33,
          11.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.9,
          5.33,
          -42
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          42,
          5.470000000000001,
          11.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -11.9,
          5.470000000000001,
          -42
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          47.33,
          0,
          11.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.9,
          0,
          -47.47
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          42,
          6.2,
          10.5
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -10.5,
          6.2,
          -42
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          2.88,
          0,
          -1.0
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          3.12,
          0,
          -1.0
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          0.88,
          0,
          -3.0
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          1.12,
          0,
          -3.0
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -0.12,
          0,
          -5
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0.12,
          0,
          -5
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.6,
          0,
          11.6
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -5.5,
          0,
          11.6
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          59.6,
          0,
          11.6
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.6,
          0,
          -59.6
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          59,
          0,
          8
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -8,
          0,
          -59
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          61,
          0,
          6.0
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -6.0,
          13.0,
          -30.0
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          10,
          0,
          6.0
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -6.0,
          0,
          -10
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          10,
          0,
          -1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          10,
          -11.6,
          11.6
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.6,
          -11.6,
          -10
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          10,
          -11.6,
          9.8
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -9.8,
          -11.6,
          -10
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          10,
          -11.9,
          0.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -0.1,
          -11.9,
          -10
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          10,
          -11.9,
          0.8
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -0.8,
          -11.9,
          -10
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          10,
          11.6,
          11.6
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.6,
          11.6,
          -10
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          10,
          11.6,
          9.8
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -9.8,
          11.6,
          -10
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          10,
          11.9,
          0.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -0.1,
          11.9,
          -10
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          10,
          11.9,
          0.8
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -0.8,
          11.9,
          -10
        ],
        "expected": true,
        "actual": true
      }
    ],
    "errors": [
      "native volume: 35251.964594, expected 35246.196661",
      "STEP volume: 35251.964594, expected 35246.196661"
    ]
  },
  {
    "state": "edited-reopened",
    "file": "edited-reopened.sc",
    "bytes": 141014,
    "measured": {
      "solids": 1,
      "parts": [
        {
          "volume": 35003.11903961455,
          "bounds": [
            [
              -12.0,
              -12.000000000000004,
              -60.0
            ],
            [
              60.0,
              12.000000000000002,
              12.0
            ]
          ]
        }
      ],
      "volume": 35003.11903961455,
      "bounds": [
        [
          -12.0,
          -12.000000000000004,
          -60.0
        ],
        [
          60.0,
          12.000000000000002,
          12.0
        ]
      ]
    },
    "step_volume": 35003.11903961454,
    "step_fixed_volume": 35003.11903961454,
    "step_integration_error": 6.043692154939091e-15,
    "step_solids": 1,
    "points": [
      {
        "point": [
          24,
          0,
          0.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -0.1,
          0,
          -24
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          24,
          3.0800000000000005,
          0.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -0.1,
          3.0800000000000005,
          -24
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          24,
          3.22,
          0.1
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -0.1,
          3.22,
          -24
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          27.08,
          0,
          0.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -0.1,
          0,
          -27.22
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          24,
          0,
          4.35
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -4.35,
          0,
          -24
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          24,
          2.8800000000000003,
          4.35
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -4.35,
          2.8800000000000003,
          -24
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          24,
          3.02,
          4.35
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -4.35,
          3.02,
          -24
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          26.88,
          0,
          4.35
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -4.35,
          0,
          -27.02
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          24,
          0,
          9.75
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -9.75,
          0,
          -24
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          24,
          4.13,
          9.75
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -9.75,
          4.13,
          -24
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          24,
          4.2700000000000005,
          9.75
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -9.75,
          4.2700000000000005,
          -24
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          28.13,
          0,
          9.75
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -9.75,
          0,
          -28.27
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          24,
          0,
          11.4
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.4,
          0,
          -24
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          24,
          5.38,
          11.4
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.4,
          5.38,
          -24
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          24,
          5.5200000000000005,
          11.4
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -11.4,
          5.5200000000000005,
          -24
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          29.38,
          0,
          11.4
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.4,
          0,
          -29.52
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          24,
          0,
          11.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.9,
          0,
          -24
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          24,
          5.58,
          11.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.9,
          5.58,
          -24
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          24,
          5.720000000000001,
          11.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -11.9,
          5.720000000000001,
          -24
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          29.58,
          0,
          11.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.9,
          0,
          -29.72
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          24,
          6.45,
          10.5
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -10.5,
          6.45,
          -24
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          42,
          0,
          0.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -0.1,
          0,
          -42
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          42,
          3.0800000000000005,
          0.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -0.1,
          3.0800000000000005,
          -42
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          42,
          3.22,
          0.1
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -0.1,
          3.22,
          -42
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          45.08,
          0,
          0.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -0.1,
          0,
          -45.22
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          42,
          0,
          4.35
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -4.35,
          0,
          -42
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          42,
          2.8800000000000003,
          4.35
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -4.35,
          2.8800000000000003,
          -42
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          42,
          3.02,
          4.35
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -4.35,
          3.02,
          -42
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          44.88,
          0,
          4.35
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -4.35,
          0,
          -45.02
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          42,
          0,
          9.75
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -9.75,
          0,
          -42
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          42,
          4.13,
          9.75
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -9.75,
          4.13,
          -42
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          42,
          4.2700000000000005,
          9.75
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -9.75,
          4.2700000000000005,
          -42
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          46.13,
          0,
          9.75
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -9.75,
          0,
          -46.27
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          42,
          0,
          11.4
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.4,
          0,
          -42
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          42,
          5.38,
          11.4
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.4,
          5.38,
          -42
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          42,
          5.5200000000000005,
          11.4
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -11.4,
          5.5200000000000005,
          -42
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          47.38,
          0,
          11.4
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.4,
          0,
          -47.52
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          42,
          0,
          11.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.9,
          0,
          -42
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          42,
          5.58,
          11.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.9,
          5.58,
          -42
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          42,
          5.720000000000001,
          11.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -11.9,
          5.720000000000001,
          -42
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          47.58,
          0,
          11.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.9,
          0,
          -47.72
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          42,
          6.45,
          10.5
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -10.5,
          6.45,
          -42
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          2.88,
          0,
          -1.0
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          3.12,
          0,
          -1.0
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          0.88,
          0,
          -3.0
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          1.12,
          0,
          -3.0
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -0.12,
          0,
          -5
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0.12,
          0,
          -5
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.6,
          0,
          11.6
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -5.5,
          0,
          11.6
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          59.6,
          0,
          11.6
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.6,
          0,
          -59.6
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          59,
          0,
          8
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -8,
          0,
          -59
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          61,
          0,
          6.0
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -6.0,
          13.0,
          -30.0
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          10,
          0,
          6.0
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -6.0,
          0,
          -10
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          10,
          0,
          -1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          10,
          -11.6,
          11.6
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.6,
          -11.6,
          -10
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          10,
          -11.6,
          9.8
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -9.8,
          -11.6,
          -10
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          10,
          -11.9,
          0.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -0.1,
          -11.9,
          -10
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          10,
          -11.9,
          0.8
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -0.8,
          -11.9,
          -10
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          10,
          11.6,
          11.6
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.6,
          11.6,
          -10
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          10,
          11.6,
          9.8
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -9.8,
          11.6,
          -10
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          10,
          11.9,
          0.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -0.1,
          11.9,
          -10
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          10,
          11.9,
          0.8
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -0.8,
          11.9,
          -10
        ],
        "expected": true,
        "actual": true
      }
    ],
    "errors": [
      "native volume: 35003.119040, expected 34997.351107",
      "STEP volume: 35003.119040, expected 34997.351107"
    ]
  }
]
```

## mitcad: FAIL

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 35246.19666124541,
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
        "volume": 35252.45006383485,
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
    "volume": 35252.45006383485,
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
  "step_volume": 35252.45006383277,
  "step_fixed_volume": 35252.45006383274,
  "step_integration_error": 4.0461215453045935e-15,
  "problem": "nominal-reopened: native volume: 35252.450064, expected 35246.196661\nnominal-reopened: STEP volume: 35252.450064, expected 35246.196661\nas built: native volume: 35252.450064, expected 35246.196661; STEP volume: 35252.450064, expected 35246.196661\nbolt_diameter_mm=5.5 mm: native volume: 35099.072274, expected 35092.818872; STEP volume: 35099.072274, expected 35092.818872\nhead_diameter_mm=10.5 mm: native volume: 35003.604510, expected 34997.351107; STEP volume: 35003.604510, expected 34997.351107\nedited-reopened: native volume: 35003.604510, expected 34997.351107\nedited-reopened: STEP volume: 35003.604510, expected 34997.351107",
  "assertions": [
    "ASSERT FAILED: nominal-reopened: native volume: 35252.450064, expected 35246.196661\nnominal-reopened: STEP volume: 35252.450064, expected 35246.196661\nas built: native volume: 35252.450064, expected 35246.196661; STEP volume: 35252.450064, expected 35246.196661\nbolt_diameter_mm=5.5 mm: native volume: 35099.072274, expected 35092.818872; STEP volume: 35099.072274, expected 35092.818872\nhead_diameter_mm=10.5 mm: native volume: 35003.604510, expected 34997.351107; STEP volume: 35003.604510, expected 34997.351107\nedited-reopened: native volume: 35003.604510, expected 34997.351107\nedited-reopened: STEP volume: 35003.604510, expected 34997.351107"
  ]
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
| As built | 35252.45006383485 / 35246.197 | native volume: 35252.450064, expected 35246.196661; STEP volume: 35252.450064, expected 35246.196661 |
| bolt_diameter_mm = 5.5 mm · [picture](mitcad/edit-01.png) | 35099.07227449886 / 35092.819 | native volume: 35099.072274, expected 35092.818872; STEP volume: 35099.072274, expected 35092.818872 |
| head_diameter_mm = 10.5 mm · [picture](mitcad/edit-02.png) | 35003.604509744 / 34997.351 | native volume: 35003.604510, expected 34997.351107; STEP volume: 35003.604510, expected 34997.351107 |

All local probe coordinates and expected values are in result.json.

### Native save and reopen

```json
[
  {
    "state": "nominal-reopened",
    "file": "nominal-reopened.mitcad",
    "bytes": 54955,
    "measured": {
      "solids": 1,
      "parts": [
        {
          "volume": 35252.45006383485,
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
      "volume": 35252.45006383485,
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
    "step_volume": 35252.45006383277,
    "step_fixed_volume": 35252.45006383274,
    "step_integration_error": 4.0461215453045935e-15,
    "step_solids": 1,
    "points": [
      {
        "point": [
          24,
          0,
          0.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -0.1,
          0,
          -24
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          24,
          2.8300000000000005,
          0.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -0.1,
          2.8300000000000005,
          -24
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          24,
          2.97,
          0.1
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -0.1,
          2.97,
          -24
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          26.83,
          0,
          0.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -0.1,
          0,
          -26.97
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          24,
          0,
          4.35
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -4.35,
          0,
          -24
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          24,
          2.6300000000000003,
          4.35
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -4.35,
          2.6300000000000003,
          -24
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          24,
          2.77,
          4.35
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -4.35,
          2.77,
          -24
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          26.63,
          0,
          4.35
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -4.35,
          0,
          -26.77
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          24,
          0,
          9.75
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -9.75,
          0,
          -24
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          24,
          3.8800000000000003,
          9.75
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -9.75,
          3.8800000000000003,
          -24
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          24,
          4.0200000000000005,
          9.75
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -9.75,
          4.0200000000000005,
          -24
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          27.88,
          0,
          9.75
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -9.75,
          0,
          -28.02
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          24,
          0,
          11.4
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.4,
          0,
          -24
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          24,
          5.13,
          11.4
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.4,
          5.13,
          -24
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          24,
          5.2700000000000005,
          11.4
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -11.4,
          5.2700000000000005,
          -24
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          29.13,
          0,
          11.4
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.4,
          0,
          -29.27
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          24,
          0,
          11.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.9,
          0,
          -24
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          24,
          5.33,
          11.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.9,
          5.33,
          -24
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          24,
          5.470000000000001,
          11.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -11.9,
          5.470000000000001,
          -24
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          29.33,
          0,
          11.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.9,
          0,
          -29.47
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          24,
          6.2,
          10.5
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -10.5,
          6.2,
          -24
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          42,
          0,
          0.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -0.1,
          0,
          -42
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          42,
          2.8300000000000005,
          0.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -0.1,
          2.8300000000000005,
          -42
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          42,
          2.97,
          0.1
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -0.1,
          2.97,
          -42
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          44.83,
          0,
          0.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -0.1,
          0,
          -44.97
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          42,
          0,
          4.35
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -4.35,
          0,
          -42
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          42,
          2.6300000000000003,
          4.35
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -4.35,
          2.6300000000000003,
          -42
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          42,
          2.77,
          4.35
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -4.35,
          2.77,
          -42
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          44.63,
          0,
          4.35
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -4.35,
          0,
          -44.77
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          42,
          0,
          9.75
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -9.75,
          0,
          -42
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          42,
          3.8800000000000003,
          9.75
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -9.75,
          3.8800000000000003,
          -42
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          42,
          4.0200000000000005,
          9.75
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -9.75,
          4.0200000000000005,
          -42
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          45.88,
          0,
          9.75
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -9.75,
          0,
          -46.02
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          42,
          0,
          11.4
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.4,
          0,
          -42
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          42,
          5.13,
          11.4
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.4,
          5.13,
          -42
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          42,
          5.2700000000000005,
          11.4
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -11.4,
          5.2700000000000005,
          -42
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          47.13,
          0,
          11.4
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.4,
          0,
          -47.27
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          42,
          0,
          11.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.9,
          0,
          -42
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          42,
          5.33,
          11.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.9,
          5.33,
          -42
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          42,
          5.470000000000001,
          11.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -11.9,
          5.470000000000001,
          -42
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          47.33,
          0,
          11.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.9,
          0,
          -47.47
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          42,
          6.2,
          10.5
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -10.5,
          6.2,
          -42
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          2.88,
          0,
          -1.0
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          3.12,
          0,
          -1.0
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          0.88,
          0,
          -3.0
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          1.12,
          0,
          -3.0
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -0.12,
          0,
          -5
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0.12,
          0,
          -5
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.6,
          0,
          11.6
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -5.5,
          0,
          11.6
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          59.6,
          0,
          11.6
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.6,
          0,
          -59.6
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          59,
          0,
          8
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -8,
          0,
          -59
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          61,
          0,
          6.0
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -6.0,
          13.0,
          -30.0
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          10,
          0,
          6.0
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -6.0,
          0,
          -10
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          10,
          0,
          -1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          10,
          -11.6,
          11.6
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.6,
          -11.6,
          -10
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          10,
          -11.6,
          9.8
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -9.8,
          -11.6,
          -10
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          10,
          -11.9,
          0.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -0.1,
          -11.9,
          -10
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          10,
          -11.9,
          0.8
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -0.8,
          -11.9,
          -10
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          10,
          11.6,
          11.6
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.6,
          11.6,
          -10
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          10,
          11.6,
          9.8
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -9.8,
          11.6,
          -10
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          10,
          11.9,
          0.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -0.1,
          11.9,
          -10
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          10,
          11.9,
          0.8
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -0.8,
          11.9,
          -10
        ],
        "expected": true,
        "actual": true
      }
    ],
    "errors": [
      "native volume: 35252.450064, expected 35246.196661",
      "STEP volume: 35252.450064, expected 35246.196661"
    ]
  },
  {
    "state": "edited-reopened",
    "file": "edited-reopened.mitcad",
    "bytes": 55049,
    "measured": {
      "solids": 1,
      "parts": [
        {
          "volume": 35003.604509744,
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
      "volume": 35003.604509744,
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
    "step_volume": 35003.60450974189,
    "step_fixed_volume": 35003.604509741825,
    "step_integration_error": 3.0649392665386817e-15,
    "step_solids": 1,
    "points": [
      {
        "point": [
          24,
          0,
          0.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -0.1,
          0,
          -24
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          24,
          3.0800000000000005,
          0.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -0.1,
          3.0800000000000005,
          -24
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          24,
          3.22,
          0.1
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -0.1,
          3.22,
          -24
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          27.08,
          0,
          0.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -0.1,
          0,
          -27.22
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          24,
          0,
          4.35
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -4.35,
          0,
          -24
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          24,
          2.8800000000000003,
          4.35
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -4.35,
          2.8800000000000003,
          -24
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          24,
          3.02,
          4.35
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -4.35,
          3.02,
          -24
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          26.88,
          0,
          4.35
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -4.35,
          0,
          -27.02
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          24,
          0,
          9.75
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -9.75,
          0,
          -24
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          24,
          4.13,
          9.75
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -9.75,
          4.13,
          -24
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          24,
          4.2700000000000005,
          9.75
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -9.75,
          4.2700000000000005,
          -24
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          28.13,
          0,
          9.75
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -9.75,
          0,
          -28.27
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          24,
          0,
          11.4
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.4,
          0,
          -24
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          24,
          5.38,
          11.4
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.4,
          5.38,
          -24
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          24,
          5.5200000000000005,
          11.4
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -11.4,
          5.5200000000000005,
          -24
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          29.38,
          0,
          11.4
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.4,
          0,
          -29.52
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          24,
          0,
          11.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.9,
          0,
          -24
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          24,
          5.58,
          11.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.9,
          5.58,
          -24
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          24,
          5.720000000000001,
          11.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -11.9,
          5.720000000000001,
          -24
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          29.58,
          0,
          11.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.9,
          0,
          -29.72
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          24,
          6.45,
          10.5
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -10.5,
          6.45,
          -24
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          42,
          0,
          0.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -0.1,
          0,
          -42
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          42,
          3.0800000000000005,
          0.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -0.1,
          3.0800000000000005,
          -42
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          42,
          3.22,
          0.1
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -0.1,
          3.22,
          -42
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          45.08,
          0,
          0.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -0.1,
          0,
          -45.22
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          42,
          0,
          4.35
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -4.35,
          0,
          -42
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          42,
          2.8800000000000003,
          4.35
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -4.35,
          2.8800000000000003,
          -42
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          42,
          3.02,
          4.35
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -4.35,
          3.02,
          -42
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          44.88,
          0,
          4.35
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -4.35,
          0,
          -45.02
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          42,
          0,
          9.75
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -9.75,
          0,
          -42
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          42,
          4.13,
          9.75
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -9.75,
          4.13,
          -42
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          42,
          4.2700000000000005,
          9.75
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -9.75,
          4.2700000000000005,
          -42
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          46.13,
          0,
          9.75
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -9.75,
          0,
          -46.27
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          42,
          0,
          11.4
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.4,
          0,
          -42
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          42,
          5.38,
          11.4
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.4,
          5.38,
          -42
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          42,
          5.5200000000000005,
          11.4
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -11.4,
          5.5200000000000005,
          -42
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          47.38,
          0,
          11.4
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.4,
          0,
          -47.52
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          42,
          0,
          11.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.9,
          0,
          -42
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          42,
          5.58,
          11.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.9,
          5.58,
          -42
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          42,
          5.720000000000001,
          11.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -11.9,
          5.720000000000001,
          -42
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          47.58,
          0,
          11.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.9,
          0,
          -47.72
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          42,
          6.45,
          10.5
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -10.5,
          6.45,
          -42
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          2.88,
          0,
          -1.0
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          3.12,
          0,
          -1.0
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          0.88,
          0,
          -3.0
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          1.12,
          0,
          -3.0
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -0.12,
          0,
          -5
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0.12,
          0,
          -5
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.6,
          0,
          11.6
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -5.5,
          0,
          11.6
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          59.6,
          0,
          11.6
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.6,
          0,
          -59.6
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          59,
          0,
          8
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -8,
          0,
          -59
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          61,
          0,
          6.0
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -6.0,
          13.0,
          -30.0
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          10,
          0,
          6.0
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -6.0,
          0,
          -10
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          10,
          0,
          -1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          10,
          -11.6,
          11.6
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.6,
          -11.6,
          -10
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          10,
          -11.6,
          9.8
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -9.8,
          -11.6,
          -10
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          10,
          -11.9,
          0.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -0.1,
          -11.9,
          -10
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          10,
          -11.9,
          0.8
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -0.8,
          -11.9,
          -10
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          10,
          11.6,
          11.6
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -11.6,
          11.6,
          -10
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          10,
          11.6,
          9.8
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -9.8,
          11.6,
          -10
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          10,
          11.9,
          0.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -0.1,
          11.9,
          -10
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          10,
          11.9,
          0.8
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -0.8,
          11.9,
          -10
        ],
        "expected": true,
        "actual": true
      }
    ],
    "errors": [
      "native volume: 35003.604510, expected 34997.351107",
      "STEP volume: 35003.604510, expected 34997.351107"
    ]
  }
]
```
