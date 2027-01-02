# angle-bracket

Named sketch faces, internal fillet and orthogonal bolt rows.

Source: https://github.com/brainboxemb/catalog.cad.cbpf/tree/main/models/basic/bracket

```python
"""Load-bearing angle with internal fillet and two orthogonal bolt rows."""
from cbf import Axis, Cylinder, Edges, Linear, Outline, Plane, Sketch

with Sketch(Plane.XZ) as profile:
    (
        Outline(0, 0).right(40).up(6)
        .left(34, name="floor").up(24, name="inside")
        .left(6).close()
    )

angle = profile.extrude(60, centered=True)
angle = angle.fillet(2, Edges.between(angle.face("floor"), angle.face("inside")))
foot_hole = Cylinder(d=8, h=20).move(x=25, y=-15, z=3)
wall_hole = Cylinder(d=6, h=20, axis=Axis.X).move(x=3, y=-15, z=20)
model = angle - foot_hole.pattern(Linear(2, y=30)) - wall_hole.pattern(Linear(2, y=30))
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 22149.026644707676,
    "bounds": [
      [
        0,
        -30,
        0
      ],
      [
        40,
        30,
        30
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
        "volume": 22149.026644707672,
        "bounds": [
          [
            -1.77635683940025e-15,
            -30.0,
            -1.7763568394002544e-15
          ],
          [
            40.0,
            30.0,
            30.0
          ]
        ]
      }
    ],
    "volume": 22149.026644707672,
    "bounds": [
      [
        -1.77635683940025e-15,
        -30.0,
        -1.7763568394002544e-15
      ],
      [
        40.0,
        30.0,
        30.0
      ]
    ]
  },
  "step_volume": 22149.026644707687,
  "step_fixed_volume": 22149.026644707676,
  "step_integration_error": 3.769546289141954e-16,
  "problem": null,
  "assertions": []
}
```

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 22149.026644707676,
    "bounds": [
      [
        0,
        -30,
        0
      ],
      [
        40,
        30,
        30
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
        "volume": 22149.026644707672,
        "bounds": [
          [
            0.0,
            -30.0,
            0.0
          ],
          [
            40.0,
            30.0,
            30.0
          ]
        ]
      }
    ],
    "volume": 22149.026644707672,
    "bounds": [
      [
        0.0,
        -30.0,
        0.0
      ],
      [
        40.0,
        30.0,
        30.0
      ]
    ]
  },
  "step_volume": 22149.026644707636,
  "step_fixed_volume": 22149.02664470757,
  "step_integration_error": 6.361109362927039e-16,
  "problem": null,
  "assertions": []
}
```
