# native-profile-stage

Original extrusion, inner fillet and three native long-edge chamfers; no seats or broad-face bevels.

Source: https://github.com/brainboxemb/catalog.cad.cbpf/blob/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/components/corner_bracket/cbpf/corner_bracket.py

```python
"""Diagnostic: original native extrusion, R4 fillet and three long-edge bevels."""
from cbf import Edges, Outline, Parameter, Plane, Sketch

arm_width_mm = Parameter(24)
arm_height_mm = Parameter(12)
horizontal_arm_length_mm = Parameter(60)
vertical_arm_length_mm = Parameter(60)
inner_corner_size_mm = Parameter(4)
outer_corner_chamfer_mm = Parameter(6)
arm_end_chamfer_mm = Parameter(3)

with Sketch(Plane.XZ) as profile:
    (
        Outline(0, 0).right(horizontal_arm_length_mm, name="inner_horizontal")
        .up(arm_height_mm, name="horizontal_tip")
        .left(horizontal_arm_length_mm + arm_height_mm, name="outer_horizontal")
        .down(arm_height_mm + vertical_arm_length_mm, name="outer_vertical")
        .right(arm_height_mm, name="vertical_tip").close(name="inner_vertical")
    )

body = profile.extrude(arm_width_mm, centered=True)
body = body.fillet(inner_corner_size_mm,
                   Edges.between(body.face("inner_horizontal"), body.face("inner_vertical")))
body = body.chamfer(outer_corner_chamfer_mm,
                    Edges.between(body.face("outer_horizontal"), body.face("outer_vertical")))
model = body.chamfer(arm_end_chamfer_mm,
                     Edges.between(body.face("horizontal_tip"), body.face("outer_horizontal")),
                     Edges.between(body.face("outer_vertical"), body.face("vertical_tip")))
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 37450.40710525538,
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
        "volume": 37450.40710525538,
        "bounds": [
          [
            -12.0,
            -12.0,
            -60.0
          ],
          [
            60.0,
            12.0,
            12.000000000000004
          ]
        ]
      }
    ],
    "volume": 37450.40710525538,
    "bounds": [
      [
        -12.0,
        -12.0,
        -60.0
      ],
      [
        60.0,
        12.0,
        12.000000000000004
      ]
    ]
  },
  "step_volume": 37450.407105255385,
  "step_fixed_volume": 37450.40710525538,
  "step_integration_error": 5.0999148510060625e-16,
  "problem": null,
  "assertions": []
}
```

### Actual native feature pattern targets

```json
{
  "expected": [],
  "patterns": [],
  "errors": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 37450.40710525538 / 37450.407 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 37450.40710525538,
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
        "volume": 37450.40710525538,
        "bounds": [
          [
            -12.0,
            -12.000000000000004,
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
    "volume": 37450.40710525538,
    "bounds": [
      [
        -12.0,
        -12.000000000000004,
        -60.0
      ],
      [
        60.0,
        12.0,
        12.0
      ]
    ]
  },
  "step_volume": 37450.40710525534,
  "step_fixed_volume": 37450.40710525534,
  "step_integration_error": 2.1656447705983114e-16,
  "problem": null,
  "assertions": []
}
```

### Actual native feature pattern targets

```json
{
  "expected": [],
  "patterns": [],
  "errors": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 37450.40710525538 / 37450.407 | PASS |

All local probe coordinates and expected values are in result.json.
