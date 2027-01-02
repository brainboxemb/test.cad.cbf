# nested-tooling-unfinished

Stop before selecting bottom rims of the nested pattern.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/pull/61

```python
"""The nested pattern before the final bottom-rim selection."""
from cbf import Box, Cylinder, Edges, Linear

plate = Box(100, 80, 12)
hole = Cylinder(d=8, h=20).move(x=-35, y=-25)
finished = (plate - hole).chamfer(1, Edges.between(plate.top, hole.side))
row = finished.pattern([hole, finished], Linear(4, x=20, skip=[1]))
model = row.pattern(row, Linear(3, y=25, skip=[1]))
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 92299.20385407122,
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
        "volume": 92299.2038540712,
        "bounds": [
          [
            -50.0,
            -40.0,
            -6.0
          ],
          [
            50.0,
            40.0,
            6.000000000000045
          ]
        ]
      }
    ],
    "volume": 92299.2038540712,
    "bounds": [
      [
        -50.0,
        -40.0,
        -6.0
      ],
      [
        50.0,
        40.0,
        6.000000000000045
      ]
    ]
  },
  "step_volume": 92299.20385407122,
  "step_fixed_volume": 92299.20385407121,
  "step_integration_error": 2.1768019234899868e-15,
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

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 92299.20385407122,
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
        "volume": 92299.20385407117,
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
    "volume": 92299.20385407117,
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
  "step_volume": 92299.20385407102,
  "step_fixed_volume": 92299.20385407105,
  "step_integration_error": 1.39937266508964e-15,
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
