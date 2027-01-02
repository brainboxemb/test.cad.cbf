# nested-tooling-explicit

Six separate holes and finishes, no pattern.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/pull/61

```python
"""The same six finished holes made without a pattern."""
from cbf import Box, Cylinder, Edges

plate = Box(100, 80, 12)
model = plate
for y in (-25, 25):
    for x in (-35, 5, 25):
        hole = Cylinder(d=8, h=20).move(x=x, y=y)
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
        "volume": 92279.56889998626,
        "bounds": [
          [
            -50.0,
            -40.0,
            -6.000000000000072
          ],
          [
            50.0,
            40.0,
            6.000000000000055
          ]
        ]
      }
    ],
    "volume": 92279.56889998626,
    "bounds": [
      [
        -50.0,
        -40.0,
        -6.000000000000072
      ],
      [
        50.0,
        40.0,
        6.000000000000055
      ]
    ]
  },
  "step_volume": 92279.56889998628,
  "step_fixed_volume": 92279.5688999863,
  "step_integration_error": 8.128120891744501e-16,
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
  "step_volume": 92279.56889998582,
  "step_fixed_volume": 92279.56889998581,
  "step_integration_error": 1.5593009696900677e-15,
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
