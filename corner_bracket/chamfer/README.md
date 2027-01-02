# chamfer

Complete 4 mm inner-chamfer catalog variant.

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
  "problem": "as built: native volume: 35251.964594, expected 35246.196661; STEP volume: 35251.964594, expected 35246.196661\nbolt_spacing_mm=19 mm: native volume: 35251.964594, expected 35246.196661; STEP volume: 35251.964594, expected 35246.196661\nbolt_y_offset_mm=1 mm: native volume: 35251.964594, expected 35246.196661; STEP volume: 35251.964594, expected 35246.196661\nbolt_offset_mm=13 mm: native volume: 35251.964594, expected 35246.196661; STEP volume: 35251.964594, expected 35246.196661\nmaterial_thickness_mm=13 mm: native volume: 35251.964594, expected 35246.196661; STEP volume: 35251.964594, expected 35246.196661\nbolt_clearance_mm=0.5 mm: native volume: 35222.721602, expected 35216.953670; STEP volume: 35222.721602, expected 35216.953670\nhead_clearance_mm=0.5 mm: native volume: 35203.703447, expected 35197.935515; STEP volume: 35203.703447, expected 35197.935515\nhead_recess_mm=1.2 mm: native volume: 35153.437965, expected 35147.670032; STEP volume: 35153.437965, expected 35147.670032\nbolt_hole_edge_relief_mm=0.25 mm: native volume: 35148.722434, expected 35142.954502; STEP volume: 35148.722434, expected 35142.954502\ninner_corner_size_mm=5 mm: native volume: 35256.933317, expected 35251.165385; STEP volume: 35256.933317, expected 35251.165385\nhorizontal_arm_length_mm=62 mm: native volume: 35824.213317, expected 35818.445385; STEP volume: 35824.213317, expected 35818.445385\nvertical_arm_length_mm=63 mm: native volume: 36675.133317, expected 36669.365385; STEP volume: 36675.133317, expected 36669.365385\narm_width_mm=26 mm: native volume: 39933.922434, expected 39927.645385; STEP volume: 39933.922434, expected 39927.645385",
  "assertions": [
    "ASSERT FAILED: as built: native volume: 35251.964594, expected 35246.196661; STEP volume: 35251.964594, expected 35246.196661\nbolt_spacing_mm=19 mm: native volume: 35251.964594, expected 35246.196661; STEP volume: 35251.964594, expected 35246.196661\nbolt_y_offset_mm=1 mm: native volume: 35251.964594, expected 35246.196661; STEP volume: 35251.964594, expected 35246.196661\nbolt_offset_mm=13 mm: native volume: 35251.964594, expected 35246.196661; STEP volume: 35251.964594, expected 35246.196661\nmaterial_thickness_mm=13 mm: native volume: 35251.964594, expected 35246.196661; STEP volume: 35251.964594, expected 35246.196661\nbolt_clearance_mm=0.5 mm: native volume: 35222.721602, expected 35216.953670; STEP volume: 35222.721602, expected 35216.953670\nhead_clearance_mm=0.5 mm: native volume: 35203.703447, expected 35197.935515; STEP volume: 35203.703447, expected 35197.935515\nhead_recess_mm=1.2 mm: native volume: 35153.437965, expected 35147.670032; STEP volume: 35153.437965, expected 35147.670032\nbolt_hole_edge_relief_mm=0.25 mm: native volume: 35148.722434, expected 35142.954502; STEP volume: 35148.722434, expected 35142.954502\ninner_corner_size_mm=5 mm: native volume: 35256.933317, expected 35251.165385; STEP volume: 35256.933317, expected 35251.165385\nhorizontal_arm_length_mm=62 mm: native volume: 35824.213317, expected 35818.445385; STEP volume: 35824.213317, expected 35818.445385\nvertical_arm_length_mm=63 mm: native volume: 36675.133317, expected 36669.365385; STEP volume: 36675.133317, expected 36669.365385\narm_width_mm=26 mm: native volume: 39933.922434, expected 39927.645385; STEP volume: 39933.922434, expected 39927.645385"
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
| bolt_spacing_mm = 19 mm · [picture](solidcraft/edit-01.png) | 35251.964593705416 / 35246.197 | native volume: 35251.964594, expected 35246.196661; STEP volume: 35251.964594, expected 35246.196661 |
| bolt_y_offset_mm = 1 mm · [picture](solidcraft/edit-02.png) | 35251.964593705416 / 35246.197 | native volume: 35251.964594, expected 35246.196661; STEP volume: 35251.964594, expected 35246.196661 |
| bolt_offset_mm = 13 mm · [picture](solidcraft/edit-03.png) | 35251.96459370542 / 35246.197 | native volume: 35251.964594, expected 35246.196661; STEP volume: 35251.964594, expected 35246.196661 |
| material_thickness_mm = 13 mm · [picture](solidcraft/edit-04.png) | 35251.96459370542 / 35246.197 | native volume: 35251.964594, expected 35246.196661; STEP volume: 35251.964594, expected 35246.196661 |
| bolt_clearance_mm = 0.5 mm · [picture](solidcraft/edit-05.png) | 35222.72160208823 / 35216.954 | native volume: 35222.721602, expected 35216.953670; STEP volume: 35222.721602, expected 35216.953670 |
| head_clearance_mm = 0.5 mm · [picture](solidcraft/edit-06.png) | 35203.70344736097 / 35197.936 | native volume: 35203.703447, expected 35197.935515; STEP volume: 35203.703447, expected 35197.935515 |
| head_recess_mm = 1.2 mm · [picture](solidcraft/edit-07.png) | 35153.43796490354 / 35147.670 | native volume: 35153.437965, expected 35147.670032; STEP volume: 35153.437965, expected 35147.670032 |
| bolt_hole_edge_relief_mm = 0.25 mm · [picture](solidcraft/edit-08.png) | 35148.722434330506 / 35142.955 | native volume: 35148.722434, expected 35142.954502; STEP volume: 35148.722434, expected 35142.954502 |
| inner_corner_size_mm = 5 mm · [picture](solidcraft/edit-09.png) | 35256.933317448034 / 35251.165 | native volume: 35256.933317, expected 35251.165385; STEP volume: 35256.933317, expected 35251.165385 |
| horizontal_arm_length_mm = 62 mm · [picture](solidcraft/edit-10.png) | 35824.21331744803 / 35818.445 | native volume: 35824.213317, expected 35818.445385; STEP volume: 35824.213317, expected 35818.445385 |
| vertical_arm_length_mm = 63 mm · [picture](solidcraft/edit-11.png) | 36675.133317448024 / 36669.365 | native volume: 36675.133317, expected 36669.365385; STEP volume: 36675.133317, expected 36669.365385 |
| arm_width_mm = 26 mm · [picture](solidcraft/edit-12.png) | 39933.92243433051 / 39927.645 | native volume: 39933.922434, expected 39927.645385; STEP volume: 39933.922434, expected 39927.645385 |

All local probe coordinates and expected values are in result.json.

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
  "problem": "as built: native volume: 35252.450064, expected 35246.196661; STEP volume: 35252.450064, expected 35246.196661\nbolt_spacing_mm=19 mm: native volume: 35252.450064, expected 35246.196661; STEP volume: 35252.450064, expected 35246.196661\nbolt_y_offset_mm=1 mm: native volume: 35252.450064, expected 35246.196661; STEP volume: 35252.450064, expected 35246.196661\nbolt_offset_mm=13 mm: native volume: 35252.450064, expected 35246.196661; STEP volume: 35252.450064, expected 35246.196661\nmaterial_thickness_mm=13 mm: native volume: 35252.450064, expected 35246.196661; STEP volume: 35252.450064, expected 35246.196661\nbolt_clearance_mm=0.5 mm: native volume: 35223.207072, expected 35216.953670; STEP volume: 35223.207072, expected 35216.953670\nhead_clearance_mm=0.5 mm: native volume: 35204.188917, expected 35197.935515; STEP volume: 35204.188917, expected 35197.935515\nhead_recess_mm=1.2 mm: native volume: 35153.923435, expected 35147.670032; STEP volume: 35153.923435, expected 35147.670032\nbolt_hole_edge_relief_mm=0.25 mm: native volume: 35149.207904, expected 35142.954502; STEP volume: 35149.207904, expected 35142.954502\ninner_corner_size_mm=5 mm: native volume: 35257.418788, expected 35251.165385; STEP volume: 35257.418788, expected 35251.165385\nhorizontal_arm_length_mm=62 mm: native volume: 35824.698788, expected 35818.445385; STEP volume: 35824.698788, expected 35818.445385\nvertical_arm_length_mm=63 mm: native volume: 36675.618788, expected 36669.365385; STEP volume: 36675.618788, expected 36669.365385\narm_width_mm=26 mm: native volume: 39934.407904, expected 39927.645385; STEP volume: 39934.407904, expected 39927.645385",
  "assertions": [
    "ASSERT FAILED: as built: native volume: 35252.450064, expected 35246.196661; STEP volume: 35252.450064, expected 35246.196661\nbolt_spacing_mm=19 mm: native volume: 35252.450064, expected 35246.196661; STEP volume: 35252.450064, expected 35246.196661\nbolt_y_offset_mm=1 mm: native volume: 35252.450064, expected 35246.196661; STEP volume: 35252.450064, expected 35246.196661\nbolt_offset_mm=13 mm: native volume: 35252.450064, expected 35246.196661; STEP volume: 35252.450064, expected 35246.196661\nmaterial_thickness_mm=13 mm: native volume: 35252.450064, expected 35246.196661; STEP volume: 35252.450064, expected 35246.196661\nbolt_clearance_mm=0.5 mm: native volume: 35223.207072, expected 35216.953670; STEP volume: 35223.207072, expected 35216.953670\nhead_clearance_mm=0.5 mm: native volume: 35204.188917, expected 35197.935515; STEP volume: 35204.188917, expected 35197.935515\nhead_recess_mm=1.2 mm: native volume: 35153.923435, expected 35147.670032; STEP volume: 35153.923435, expected 35147.670032\nbolt_hole_edge_relief_mm=0.25 mm: native volume: 35149.207904, expected 35142.954502; STEP volume: 35149.207904, expected 35142.954502\ninner_corner_size_mm=5 mm: native volume: 35257.418788, expected 35251.165385; STEP volume: 35257.418788, expected 35251.165385\nhorizontal_arm_length_mm=62 mm: native volume: 35824.698788, expected 35818.445385; STEP volume: 35824.698788, expected 35818.445385\nvertical_arm_length_mm=63 mm: native volume: 36675.618788, expected 36669.365385; STEP volume: 36675.618788, expected 36669.365385\narm_width_mm=26 mm: native volume: 39934.407904, expected 39927.645385; STEP volume: 39934.407904, expected 39927.645385"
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
| bolt_spacing_mm = 19 mm · [picture](mitcad/edit-01.png) | 35252.45006383486 / 35246.197 | native volume: 35252.450064, expected 35246.196661; STEP volume: 35252.450064, expected 35246.196661 |
| bolt_y_offset_mm = 1 mm · [picture](mitcad/edit-02.png) | 35252.450063834855 / 35246.197 | native volume: 35252.450064, expected 35246.196661; STEP volume: 35252.450064, expected 35246.196661 |
| bolt_offset_mm = 13 mm · [picture](mitcad/edit-03.png) | 35252.450063834855 / 35246.197 | native volume: 35252.450064, expected 35246.196661; STEP volume: 35252.450064, expected 35246.196661 |
| material_thickness_mm = 13 mm · [picture](mitcad/edit-04.png) | 35252.45006383486 / 35246.197 | native volume: 35252.450064, expected 35246.196661; STEP volume: 35252.450064, expected 35246.196661 |
| bolt_clearance_mm = 0.5 mm · [picture](mitcad/edit-05.png) | 35223.20707221766 / 35216.954 | native volume: 35223.207072, expected 35216.953670; STEP volume: 35223.207072, expected 35216.953670 |
| head_clearance_mm = 0.5 mm · [picture](mitcad/edit-06.png) | 35204.18891749041 / 35197.936 | native volume: 35204.188917, expected 35197.935515; STEP volume: 35204.188917, expected 35197.935515 |
| head_recess_mm = 1.2 mm · [picture](mitcad/edit-07.png) | 35153.92343503301 / 35147.670 | native volume: 35153.923435, expected 35147.670032; STEP volume: 35153.923435, expected 35147.670032 |
| bolt_hole_edge_relief_mm = 0.25 mm · [picture](mitcad/edit-08.png) | 35149.20790445995 / 35142.955 | native volume: 35149.207904, expected 35142.954502; STEP volume: 35149.207904, expected 35142.954502 |
| inner_corner_size_mm = 5 mm · [picture](mitcad/edit-09.png) | 35257.4187875775 / 35251.165 | native volume: 35257.418788, expected 35251.165385; STEP volume: 35257.418788, expected 35251.165385 |
| horizontal_arm_length_mm = 62 mm · [picture](mitcad/edit-10.png) | 35824.69878757749 / 35818.445 | native volume: 35824.698788, expected 35818.445385; STEP volume: 35824.698788, expected 35818.445385 |
| vertical_arm_length_mm = 63 mm · [picture](mitcad/edit-11.png) | 36675.618787577485 / 36669.365 | native volume: 36675.618788, expected 36669.365385; STEP volume: 36675.618788, expected 36669.365385 |
| arm_width_mm = 26 mm · [picture](mitcad/edit-12.png) | 39934.40790445995 / 39927.645 | native volume: 39934.407904, expected 39927.645385; STEP volume: 39934.407904, expected 39927.645385 |

All local probe coordinates and expected values are in result.json.
