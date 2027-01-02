# sharp

Complete sharp-corner catalog variant.

Source: https://github.com/brainboxemb/catalog.cad.cbpf/blob/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/components/corner_bracket/cbpf/corner_bracket.py

```python
"""Full catalog corner bracket, sharp inner corner."""
from cbf import Axis, Edges, Linear, Outline, Parameter, Plane, Sketch

arm_width_mm = Parameter(24)
arm_height_mm = Parameter(12)
horizontal_arm_length_mm = Parameter(60)
vertical_arm_length_mm = Parameter(60)
outer_corner_chamfer_mm = Parameter(6)
arm_end_chamfer_mm = Parameter(3)
side_edge_chamfer_mm = Parameter(2)
elephant_foot_relief_mm = Parameter(0.6)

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
    "volume": 35053.32842228119,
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
        "volume": 35057.396422281214,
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
    "volume": 35057.396422281214,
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
  "step_volume": 35057.39642228121,
  "step_fixed_volume": 35057.396422281214,
  "step_integration_error": 4.07295906925222e-15,
  "problem": "as built: native volume: 35057.396422, expected 35053.328422; STEP volume: 35057.396422, expected 35053.328422\nbolt_spacing_mm=19 mm: native volume: 35057.396422, expected 35053.328422; STEP volume: 35057.396422, expected 35053.328422\nbolt_y_offset_mm=1 mm: native volume: 35057.396422, expected 35053.328422; STEP volume: 35057.396422, expected 35053.328422\nbolt_offset_mm=13 mm: native volume: 35057.396422, expected 35053.328422; STEP volume: 35057.396422, expected 35053.328422\nmaterial_thickness_mm=13 mm: native volume: 35057.396422, expected 35053.328422; STEP volume: 35057.396422, expected 35053.328422\nbolt_clearance_mm=0.5 mm: native volume: 35028.153431, expected 35024.085431; STEP volume: 35028.153431, expected 35024.085431\nhead_clearance_mm=0.5 mm: native volume: 35009.135276, expected 35005.067276; STEP volume: 35009.135276, expected 35005.067276\nhead_recess_mm=1.2 mm: native volume: 34958.869793, expected 34954.801793; STEP volume: 34958.869793, expected 34954.801793\nbolt_hole_edge_relief_mm=0.25 mm: native volume: 34954.154263, expected 34950.086263; STEP volume: 34954.154263, expected 34950.086263\nhorizontal_arm_length_mm=62 mm: native volume: 35521.434263, expected 35517.366263; STEP volume: 35521.434263, expected 35517.366263\nvertical_arm_length_mm=63 mm: native volume: 36372.354263, expected 36368.286263; STEP volume: 36372.354263, expected 36368.286263\narm_width_mm=26 mm: native volume: 39605.994263, expected 39601.566263; STEP volume: 39605.994263, expected 39601.566263",
  "assertions": [
    "ASSERT FAILED: as built: native volume: 35057.396422, expected 35053.328422; STEP volume: 35057.396422, expected 35053.328422\nbolt_spacing_mm=19 mm: native volume: 35057.396422, expected 35053.328422; STEP volume: 35057.396422, expected 35053.328422\nbolt_y_offset_mm=1 mm: native volume: 35057.396422, expected 35053.328422; STEP volume: 35057.396422, expected 35053.328422\nbolt_offset_mm=13 mm: native volume: 35057.396422, expected 35053.328422; STEP volume: 35057.396422, expected 35053.328422\nmaterial_thickness_mm=13 mm: native volume: 35057.396422, expected 35053.328422; STEP volume: 35057.396422, expected 35053.328422\nbolt_clearance_mm=0.5 mm: native volume: 35028.153431, expected 35024.085431; STEP volume: 35028.153431, expected 35024.085431\nhead_clearance_mm=0.5 mm: native volume: 35009.135276, expected 35005.067276; STEP volume: 35009.135276, expected 35005.067276\nhead_recess_mm=1.2 mm: native volume: 34958.869793, expected 34954.801793; STEP volume: 34958.869793, expected 34954.801793\nbolt_hole_edge_relief_mm=0.25 mm: native volume: 34954.154263, expected 34950.086263; STEP volume: 34954.154263, expected 34950.086263\nhorizontal_arm_length_mm=62 mm: native volume: 35521.434263, expected 35517.366263; STEP volume: 35521.434263, expected 35517.366263\nvertical_arm_length_mm=63 mm: native volume: 36372.354263, expected 36368.286263; STEP volume: 36372.354263, expected 36368.286263\narm_width_mm=26 mm: native volume: 39605.994263, expected 39601.566263; STEP volume: 39605.994263, expected 39601.566263"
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
| As built | 35057.396422281214 / 35053.328 | native volume: 35057.396422, expected 35053.328422; STEP volume: 35057.396422, expected 35053.328422 |
| bolt_spacing_mm = 19 mm · [picture](solidcraft/edit-01.png) | 35057.396422281214 / 35053.328 | native volume: 35057.396422, expected 35053.328422; STEP volume: 35057.396422, expected 35053.328422 |
| bolt_y_offset_mm = 1 mm · [picture](solidcraft/edit-02.png) | 35057.396422281214 / 35053.328 | native volume: 35057.396422, expected 35053.328422; STEP volume: 35057.396422, expected 35053.328422 |
| bolt_offset_mm = 13 mm · [picture](solidcraft/edit-03.png) | 35057.39642228122 / 35053.328 | native volume: 35057.396422, expected 35053.328422; STEP volume: 35057.396422, expected 35053.328422 |
| material_thickness_mm = 13 mm · [picture](solidcraft/edit-04.png) | 35057.396422281214 / 35053.328 | native volume: 35057.396422, expected 35053.328422; STEP volume: 35057.396422, expected 35053.328422 |
| bolt_clearance_mm = 0.5 mm · [picture](solidcraft/edit-05.png) | 35028.15343066403 / 35024.085 | native volume: 35028.153431, expected 35024.085431; STEP volume: 35028.153431, expected 35024.085431 |
| head_clearance_mm = 0.5 mm · [picture](solidcraft/edit-06.png) | 35009.13527593676 / 35005.067 | native volume: 35009.135276, expected 35005.067276; STEP volume: 35009.135276, expected 35005.067276 |
| head_recess_mm = 1.2 mm · [picture](solidcraft/edit-07.png) | 34958.86979347933 / 34954.802 | native volume: 34958.869793, expected 34954.801793; STEP volume: 34958.869793, expected 34954.801793 |
| bolt_hole_edge_relief_mm = 0.25 mm · [picture](solidcraft/edit-08.png) | 34954.1542629063 / 34950.086 | native volume: 34954.154263, expected 34950.086263; STEP volume: 34954.154263, expected 34950.086263 |
| horizontal_arm_length_mm = 62 mm · [picture](solidcraft/edit-09.png) | 35521.434262906296 / 35517.366 | native volume: 35521.434263, expected 35517.366263; STEP volume: 35521.434263, expected 35517.366263 |
| vertical_arm_length_mm = 63 mm · [picture](solidcraft/edit-10.png) | 36372.354262906294 / 36368.286 | native volume: 36372.354263, expected 36368.286263; STEP volume: 36372.354263, expected 36368.286263 |
| arm_width_mm = 26 mm · [picture](solidcraft/edit-11.png) | 39605.9942629063 / 39601.566 | native volume: 39605.994263, expected 39601.566263; STEP volume: 39605.994263, expected 39601.566263 |

All local probe coordinates and expected values are in result.json.

## mitcad: FAIL

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 35053.32842228119,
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
        "volume": 35057.93642228117,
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
    "volume": 35057.93642228117,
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
  "step_volume": 35057.93642227905,
  "step_fixed_volume": 35057.93642227898,
  "step_integration_error": 3.8819613778351734e-15,
  "problem": "as built: native volume: 35057.936422, expected 35053.328422; STEP volume: 35057.936422, expected 35053.328422\nbolt_spacing_mm=19 mm: native volume: 35057.936422, expected 35053.328422; STEP volume: 35057.936422, expected 35053.328422\nbolt_y_offset_mm=1 mm: native volume: 35057.936422, expected 35053.328422; STEP volume: 35057.936422, expected 35053.328422\nbolt_offset_mm=13 mm: native volume: 35057.936422, expected 35053.328422; STEP volume: 35057.936422, expected 35053.328422\nmaterial_thickness_mm=13 mm: native volume: 35057.936422, expected 35053.328422; STEP volume: 35057.936422, expected 35053.328422\nbolt_clearance_mm=0.5 mm: native volume: 35028.693431, expected 35024.085431; STEP volume: 35028.693431, expected 35024.085431\nhead_clearance_mm=0.5 mm: native volume: 35009.675276, expected 35005.067276; STEP volume: 35009.675276, expected 35005.067276\nhead_recess_mm=1.2 mm: native volume: 34959.409793, expected 34954.801793; STEP volume: 34959.409793, expected 34954.801793\nbolt_hole_edge_relief_mm=0.25 mm: native volume: 34954.694263, expected 34950.086263; STEP volume: 34954.694263, expected 34950.086263\nhorizontal_arm_length_mm=62 mm: native volume: 35521.974263, expected 35517.366263; STEP volume: 35521.974263, expected 35517.366263\nvertical_arm_length_mm=63 mm: native volume: 36372.894263, expected 36368.286263; STEP volume: 36372.894263, expected 36368.286263\narm_width_mm=26 mm: native volume: 39606.534263, expected 39601.566263; STEP volume: 39606.534263, expected 39601.566263",
  "assertions": [
    "ASSERT FAILED: as built: native volume: 35057.936422, expected 35053.328422; STEP volume: 35057.936422, expected 35053.328422\nbolt_spacing_mm=19 mm: native volume: 35057.936422, expected 35053.328422; STEP volume: 35057.936422, expected 35053.328422\nbolt_y_offset_mm=1 mm: native volume: 35057.936422, expected 35053.328422; STEP volume: 35057.936422, expected 35053.328422\nbolt_offset_mm=13 mm: native volume: 35057.936422, expected 35053.328422; STEP volume: 35057.936422, expected 35053.328422\nmaterial_thickness_mm=13 mm: native volume: 35057.936422, expected 35053.328422; STEP volume: 35057.936422, expected 35053.328422\nbolt_clearance_mm=0.5 mm: native volume: 35028.693431, expected 35024.085431; STEP volume: 35028.693431, expected 35024.085431\nhead_clearance_mm=0.5 mm: native volume: 35009.675276, expected 35005.067276; STEP volume: 35009.675276, expected 35005.067276\nhead_recess_mm=1.2 mm: native volume: 34959.409793, expected 34954.801793; STEP volume: 34959.409793, expected 34954.801793\nbolt_hole_edge_relief_mm=0.25 mm: native volume: 34954.694263, expected 34950.086263; STEP volume: 34954.694263, expected 34950.086263\nhorizontal_arm_length_mm=62 mm: native volume: 35521.974263, expected 35517.366263; STEP volume: 35521.974263, expected 35517.366263\nvertical_arm_length_mm=63 mm: native volume: 36372.894263, expected 36368.286263; STEP volume: 36372.894263, expected 36368.286263\narm_width_mm=26 mm: native volume: 39606.534263, expected 39601.566263; STEP volume: 39606.534263, expected 39601.566263"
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
| As built | 35057.93642228117 / 35053.328 | native volume: 35057.936422, expected 35053.328422; STEP volume: 35057.936422, expected 35053.328422 |
| bolt_spacing_mm = 19 mm · [picture](mitcad/edit-01.png) | 35057.936422281186 / 35053.328 | native volume: 35057.936422, expected 35053.328422; STEP volume: 35057.936422, expected 35053.328422 |
| bolt_y_offset_mm = 1 mm · [picture](mitcad/edit-02.png) | 35057.936422281186 / 35053.328 | native volume: 35057.936422, expected 35053.328422; STEP volume: 35057.936422, expected 35053.328422 |
| bolt_offset_mm = 13 mm · [picture](mitcad/edit-03.png) | 35057.93642228119 / 35053.328 | native volume: 35057.936422, expected 35053.328422; STEP volume: 35057.936422, expected 35053.328422 |
| material_thickness_mm = 13 mm · [picture](mitcad/edit-04.png) | 35057.9364222812 / 35053.328 | native volume: 35057.936422, expected 35053.328422; STEP volume: 35057.936422, expected 35053.328422 |
| bolt_clearance_mm = 0.5 mm · [picture](mitcad/edit-05.png) | 35028.693430664 / 35024.085 | native volume: 35028.693431, expected 35024.085431; STEP volume: 35028.693431, expected 35024.085431 |
| head_clearance_mm = 0.5 mm · [picture](mitcad/edit-06.png) | 35009.67527593675 / 35005.067 | native volume: 35009.675276, expected 35005.067276; STEP volume: 35009.675276, expected 35005.067276 |
| head_recess_mm = 1.2 mm · [picture](mitcad/edit-07.png) | 34959.40979347931 / 34954.802 | native volume: 34959.409793, expected 34954.801793; STEP volume: 34959.409793, expected 34954.801793 |
| bolt_hole_edge_relief_mm = 0.25 mm · [picture](mitcad/edit-08.png) | 34954.69426290629 / 34950.086 | native volume: 34954.694263, expected 34950.086263; STEP volume: 34954.694263, expected 34950.086263 |
| horizontal_arm_length_mm = 62 mm · [picture](mitcad/edit-09.png) | 35521.974262906304 / 35517.366 | native volume: 35521.974263, expected 35517.366263; STEP volume: 35521.974263, expected 35517.366263 |
| vertical_arm_length_mm = 63 mm · [picture](mitcad/edit-10.png) | 36372.89426290627 / 36368.286 | native volume: 36372.894263, expected 36368.286263; STEP volume: 36372.894263, expected 36368.286263 |
| arm_width_mm = 26 mm · [picture](mitcad/edit-11.png) | 39606.5342629063 / 39601.566 | native volume: 39606.534263, expected 39601.566263; STEP volume: 39606.534263, expected 39601.566263 |

All local probe coordinates and expected values are in result.json.
