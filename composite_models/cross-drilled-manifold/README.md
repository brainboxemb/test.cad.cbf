# cross-drilled-manifold

Intersecting flow passages, four counterbores and two selected axial chamfers.

Source: New composite verification model

```python
"""Intersecting passages, stepped mounting bores and two finished port entrances."""
from cbf import Axis, Box, Cylinder, Edges, Linear, Rectangular

stock = Box(70, 50, 30)
main = Cylinder(d=12, h=80, axis=Axis.X)
cross = Cylinder(d=12, h=60, axis=Axis.Y)
port = Cylinder(d=12, h=20).move(x=-22, z=10)
ports = port.pattern(Linear(2, x=44))
mount = Cylinder(d=5, h=40).move(x=-28, y=-18)
counter = Cylinder(d=10, h=10).move(x=-28, y=-18, z=15)
layout = Rectangular(2, 2, x=56, y=36)
part = stock - main - cross - ports - mount.pattern(layout) - counter.pattern(layout)
part = part.chamfer(1, Edges.between(stock.right, main.side))
model = part.chamfer(1, Edges.between(stock.left, main.side))
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 86765.31442838114,
    "bounds": [
      [
        -35,
        -25,
        -15
      ],
      [
        35,
        25,
        15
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
        "volume": 86765.31442838111,
        "bounds": [
          [
            -35.000000000000064,
            -25.0,
            -15.0
          ],
          [
            35.000000000000064,
            25.0,
            15.0
          ]
        ]
      }
    ],
    "volume": 86765.31442838111,
    "bounds": [
      [
        -35.000000000000064,
        -25.0,
        -15.0
      ],
      [
        35.000000000000064,
        25.0,
        15.0
      ]
    ]
  },
  "step_volume": 86765.31422650476,
  "step_fixed_volume": 86765.31382345685,
  "step_integration_error": 6.723026109892798e-13,
  "problem": null,
  "assertions": []
}
```

## mitcad: UNEXPECTED PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

Finding: [QF-005](../../findings.md) · documented · raw result: passed

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 86765.31442838114,
    "bounds": [
      [
        -35,
        -25,
        -15
      ],
      [
        35,
        25,
        15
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
        "volume": 86765.31442838478,
        "bounds": [
          [
            -35.0,
            -25.0,
            -15.0
          ],
          [
            35.0,
            25.0,
            15.0
          ]
        ]
      }
    ],
    "volume": 86765.31442838478,
    "bounds": [
      [
        -35.0,
        -25.0,
        -15.0
      ],
      [
        35.0,
        25.0,
        15.0
      ]
    ]
  },
  "step_volume": 86765.3144283836,
  "step_fixed_volume": 86765.31442842784,
  "step_integration_error": 7.018405924073567e-16,
  "problem": null,
  "assertions": []
}
```
