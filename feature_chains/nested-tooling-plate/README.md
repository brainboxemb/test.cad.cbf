# nested-tooling-plate

Repeat a finished row, preserve suppression and select all bottom rims.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/pull/61

```python
"""Repeat a finished hole row and finish all retained bottom rims afterwards."""
from cbf import Box, Cylinder, Edges, Linear

plate = Box(100, 80, 12)
hole = Cylinder(d=8, h=20).move(x=-35, y=-25)
drilled = plate - hole
finished = drilled.chamfer(1, Edges.between(plate.top, hole.side))
row = finished.pattern([hole, finished], Linear(4, x=20, skip=[1]))
grid = row.pattern(row, Linear(3, y=25, skip=[1]))
model = grid.chamfer(0.5, Edges.between(plate.bottom, hole.side))
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 92279.56889998629,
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
        "volume": 92279.56889998623,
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
    "volume": 92279.56889998623,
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
  "step_volume": 92279.56889998628,
  "step_fixed_volume": 92279.56889998628,
  "step_integration_error": 1.4393547412463913e-15,
  "problem": null,
  "assertions": []
}
```

### Actual native feature pattern targets

```json
{
  "expected": [
    2,
    null
  ],
  "patterns": [
    {
      "command": "solid.pattern.rectangular",
      "features": [
        "Cut 1",
        "Chamfer 1"
      ],
      "bodies": []
    },
    {
      "command": "solid.pattern.rectangular",
      "features": [
        "Cut 1",
        "Chamfer 1",
        "Pattern 1"
      ],
      "bodies": []
    }
  ],
  "errors": []
}
```

## mitcad: UNEXPECTED PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

Finding: [QF-005-B](../../findings.md) · documented · raw result: passed

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 92279.56889998629,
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
        "volume": 92279.56889998632,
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
    "volume": 92279.56889998632,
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
  "step_volume": 92279.56889998587,
  "step_fixed_volume": 92279.56889998585,
  "step_integration_error": 1.5593009696900677e-15,
  "problem": null,
  "assertions": []
}
```

### Actual native feature pattern targets

```json
{
  "expected": [
    2,
    null
  ],
  "patterns": [
    {
      "command": "rectangular_pattern",
      "features": [
        "F2",
        "F3"
      ],
      "bodies": []
    },
    {
      "command": "rectangular_pattern",
      "features": [
        "F2",
        "F3",
        "F4"
      ],
      "bodies": []
    }
  ],
  "errors": []
}
```
