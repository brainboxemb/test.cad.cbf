# nested-tooling-row-before

Repeat the first top chamfer, then select bottom rims.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/pull/61

```python
"""Repeat a finished hole once, then select the remaining bottom rims."""
from cbf import Box, Cylinder, Edges, Linear

plate = Box(100, 80, 12)
hole = Cylinder(d=8, h=20).move(x=-35, y=-25)
finished = (plate - hole).chamfer(1, Edges.between(plate.top, hole.side))
row = finished.pattern([hole, finished], Linear(4, x=20, skip=[1]))
model = row.chamfer(0.5, Edges.between(plate.bottom, hole.side))
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 94139.78444999314,
    "bounds": [
      [
        -50,
        -40,
        -6
      ],
      [
        50,
        40,
        6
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
        "volume": 94139.78444999311,
        "bounds": [
          [
            -50.0,
            -40.0,
            -6.0000000000000275
          ],
          [
            50.0,
            40.0,
            6.000000000000045
          ]
        ]
      }
    ],
    "volume": 94139.78444999311,
    "bounds": [
      [
        -50.0,
        -40.0,
        -6.0000000000000275
      ],
      [
        50.0,
        40.0,
        6.000000000000045
      ]
    ]
  },
  "step_volume": 94139.78444999315,
  "step_fixed_volume": 94139.78444999315,
  "step_integration_error": 6.008691519434759e-16,
  "problem": null,
  "assertions": []
}
```

### Actual native feature pattern targets

```json
{
  "expected": [
    2
  ],
  "patterns": [
    {
      "command": "solid.pattern.rectangular",
      "features": [
        "Cut 1",
        "Chamfer 1"
      ],
      "bodies": []
    }
  ],
  "errors": []
}
```

## mitcad: UNEXPECTED PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

Finding: [QF-005-ROW](../../findings.md) · documented · raw result: passed

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 94139.78444999314,
    "bounds": [
      [
        -50,
        -40,
        -6
      ],
      [
        50,
        40,
        6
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
        "volume": 94139.78444999314,
        "bounds": [
          [
            -50.0,
            -40.0,
            -6.0
          ],
          [
            50.0,
            40.0,
            6.0
          ]
        ]
      }
    ],
    "volume": 94139.78444999314,
    "bounds": [
      [
        -50.0,
        -40.0,
        -6.0
      ],
      [
        50.0,
        40.0,
        6.0
      ]
    ]
  },
  "step_volume": 94139.78444999295,
  "step_fixed_volume": 94139.78444999296,
  "step_integration_error": 6.361109362927041e-16,
  "problem": null,
  "assertions": []
}
```

### Actual native feature pattern targets

```json
{
  "expected": [
    2
  ],
  "patterns": [
    {
      "command": "rectangular_pattern",
      "features": [
        "F2",
        "F3"
      ],
      "bodies": []
    }
  ],
  "errors": []
}
```
