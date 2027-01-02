# counterbored-flange-fresh-six

Fresh six-hole flange, built with separate cuts and chamfers.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/pull/61

```python
"""Six separately placed bolt cuts, counterbores and chamfers."""
from math import cos, pi, sin

from cbf import Cylinder, Edges

deck = Cylinder(d=100, h=16)
hub = Cylinder(d=44, h=12).move(z=14)
model = deck + hub - Cylinder(d=24, h=40).move(z=6)

for index in range(6):
    angle = index * pi / 3
    x, y = 35 * cos(angle), 35 * sin(angle)
    bolt = Cylinder(d=6, h=30).move(x=x, y=y)
    counter = Cylinder(d=12, h=10).move(x=x, y=y, z=8)
    model = model - bolt - counter
    model = model.chamfer(1, Edges.between(deck.top, counter.side))
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 125864.76807342148,
    "bounds": [
      [
        -50,
        -50,
        -8
      ],
      [
        50,
        50,
        20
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
        "volume": 125864.76807342148,
        "bounds": [
          [
            -49.99999999999999,
            -50.0,
            -8.000000000000004
          ],
          [
            50.0,
            50.0,
            20.000000000000004
          ]
        ]
      }
    ],
    "volume": 125864.76807342148,
    "bounds": [
      [
        -49.99999999999999,
        -50.0,
        -8.000000000000004
      ],
      [
        50.0,
        50.0,
        20.000000000000004
      ]
    ]
  },
  "step_volume": 125864.76807342148,
  "step_fixed_volume": 125864.76807342151,
  "step_integration_error": 7.459830901167403e-16,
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

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 125864.76807342148,
    "bounds": [
      [
        -50,
        -50,
        -8
      ],
      [
        50,
        50,
        20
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
        "volume": 125864.76807342145,
        "bounds": [
          [
            -50.0,
            -50.0,
            -8.0
          ],
          [
            50.0,
            50.0,
            20.0
          ]
        ]
      }
    ],
    "volume": 125864.76807342145,
    "bounds": [
      [
        -50.0,
        -50.0,
        -8.0
      ],
      [
        50.0,
        50.0,
        20.0
      ]
    ]
  },
  "step_volume": 125864.76807342119,
  "step_fixed_volume": 125864.76807342622,
  "step_integration_error": 8.951797081389948e-16,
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
