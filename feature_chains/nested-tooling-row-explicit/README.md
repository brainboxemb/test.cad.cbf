# nested-tooling-row-explicit

Three separate holes and finishes, no pattern.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/pull/61

```python
"""Independently placed cutters and their two chamfers; no pattern."""
from cbf import Box, Cylinder, Edges

plate = Box(100, 80, 12)
model = plate
for x in (-35, 5, 25):
    hole = Cylinder(d=8, h=20).move(x=x, y=-25)
    model = model - hole
    model = model.chamfer(1, Edges.between(plate.top, hole.side))
    model = model.chamfer(0.5, Edges.between(plate.bottom, hole.side))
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
        "volume": 94139.78444999312,
        "bounds": [
          [
            -50.0,
            -40.0,
            -6.000000000000053
          ],
          [
            50.0,
            40.0,
            6.000000000000055
          ]
        ]
      }
    ],
    "volume": 94139.78444999312,
    "bounds": [
      [
        -50.0,
        -40.0,
        -6.000000000000053
      ],
      [
        50.0,
        40.0,
        6.000000000000055
      ]
    ]
  },
  "step_volume": 94139.78444999315,
  "step_fixed_volume": 94139.78444999315,
  "step_integration_error": 6.108372744486107e-16,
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
        "volume": 94139.78444999315,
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
    "volume": 94139.78444999315,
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
  "step_volume": 94139.7844499929,
  "step_fixed_volume": 94139.78444999293,
  "step_integration_error": 7.330047293415264e-16,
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
