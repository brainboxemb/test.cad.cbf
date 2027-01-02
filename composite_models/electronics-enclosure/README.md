# electronics-enclosure

Rounded shell with bored standoffs and a side connector opening.

Source: https://github.com/brainboxemb/catalog.cad.cbpf/tree/main/models/basic/plastic_enclosure

```python
"""Rounded shell with two bored standoffs and a connector opening."""
from cbf import Anchor, Axis, Box, Cylinder, Edges, Linear, this

housing = Box(80, 50, 30, anchor=Anchor.BOTTOM)
housing = housing.fillet(6, Edges.along(Axis.Z))
tray = housing.shell(2, open=this.top)
post = Cylinder(d=7, h=12).move(x=-30, y=-15, z=8)
posts = post.pattern(Linear(2, x=60, y=30))
bore = Cylinder(d=2.5, h=12).move(x=-30, y=-15, z=8)
bores = bore.pattern(Linear(2, x=60, y=30))
connector = Box(8, 16, 8).move(x=40, z=15)
model = tray + posts - bores - connector
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 22119.305072714535,
    "bounds": [
      [
        -40,
        -25,
        0
      ],
      [
        40,
        25,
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
        "volume": 22119.30507271453,
        "bounds": [
          [
            -40.0,
            -25.0,
            0.0
          ],
          [
            40.0,
            25.0,
            30.0
          ]
        ]
      }
    ],
    "volume": 22119.30507271453,
    "bounds": [
      [
        -40.0,
        -25.0,
        0.0
      ],
      [
        40.0,
        25.0,
        30.0
      ]
    ]
  },
  "step_volume": 22119.305072714513,
  "step_fixed_volume": 22119.305072714516,
  "step_integration_error": 6.785183320455477e-16,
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
    "volume": 22119.305072714535,
    "bounds": [
      [
        -40,
        -25,
        0
      ],
      [
        40,
        25,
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
        "volume": 22119.305072714567,
        "bounds": [
          [
            -40.0,
            -25.0,
            0.0
          ],
          [
            40.0,
            25.0,
            30.0
          ]
        ]
      }
    ],
    "volume": 22119.305072714567,
    "bounds": [
      [
        -40.0,
        -25.0,
        0.0
      ],
      [
        40.0,
        25.0,
        30.0
      ]
    ]
  },
  "step_volume": 22119.305072714254,
  "step_fixed_volume": 22119.305072714793,
  "step_integration_error": 4.986264812351601e-16,
  "problem": null,
  "assertions": []
}
```
