# mirror-row3-row-bottom-z90

Select the complete named row, never the equal mirrored row.

Source: CBF MIRROR-02 and PATTERN-03 extended

```python
from cbf import Box, Cylinder, Linear, Plane, Edges

plate = Box(100, 60, 10)
seed = Cylinder(d=6, h=20).move(x=-30, y=12)
row = seed.pattern(Linear(3, x=20))
image = row.mirror(Plane.XZ)
part = plate - row - image
part = part.rotate(z=90)
model = part.chamfer(1, Edges.between(plate.bottom, row.side))
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 58272.12404052562,
    "bounds": [
      [
        -30,
        -50,
        -5
      ],
      [
        30,
        50,
        5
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
        "volume": 58272.124040525625,
        "bounds": [
          [
            -30.000000000000004,
            -50.0,
            -5.000000000000012
          ],
          [
            30.000000000000004,
            50.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 58272.124040525625,
    "bounds": [
      [
        -30.000000000000004,
        -50.0,
        -5.000000000000012
      ],
      [
        30.000000000000004,
        50.0,
        5.0
      ]
    ]
  },
  "step_volume": 58272.12404052561,
  "step_fixed_volume": 58272.12404052562,
  "step_integration_error": 1.6706796103753472e-15,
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
    "volume": 58272.12404052562,
    "bounds": [
      [
        -30,
        -50,
        -5
      ],
      [
        30,
        50,
        5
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
        "volume": 58272.12404052563,
        "bounds": [
          [
            -30.0,
            -50.0,
            -5.0
          ],
          [
            30.0,
            50.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 58272.12404052563,
    "bounds": [
      [
        -30.0,
        -50.0,
        -5.0
      ],
      [
        30.0,
        50.0,
        5.0
      ]
    ]
  },
  "step_volume": 58272.12404052557,
  "step_fixed_volume": 58272.12404052555,
  "step_integration_error": 5.654319433712905e-16,
  "problem": null,
  "assertions": []
}
```
