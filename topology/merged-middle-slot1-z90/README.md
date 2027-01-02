# merged-middle-slot1-z90

All surviving pieces of the merged top must be selected.

Source: New extended case

```python
from cbf import Box, Edges

left = Box(20, 20, 10).move(x=-20)
middle = Box(20, 20, 10)
right = Box(20, 20, 10).move(x=20)
part = (left + middle) + right
part = part - Box(4, 30, 4).move(z=5)
part = part.rotate(z=90)
model = part.chamfer(0.5, Edges.around(middle.top))
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 11816.333333333334,
    "bounds": [
      [
        -30,
        -10,
        -5
      ],
      [
        -10,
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
        "volume": 11816.333333333334,
        "bounds": [
          [
            -30.0,
            -10.0,
            -5.0
          ],
          [
            -10.0,
            50.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 11816.333333333334,
    "bounds": [
      [
        -30.0,
        -10.0,
        -5.0
      ],
      [
        -10.0,
        50.0,
        5.0
      ]
    ]
  },
  "step_volume": 11816.33333333333,
  "step_fixed_volume": 11816.333333333328,
  "step_integration_error": 1.065025487843206e-15,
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
    "volume": 11816.333333333334,
    "bounds": [
      [
        -30,
        -10,
        -5
      ],
      [
        -10,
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
        "volume": 11816.333333333338,
        "bounds": [
          [
            -30.0,
            -10.0,
            -5.0
          ],
          [
            -9.999999999999996,
            50.0,
            5.000000000000001
          ]
        ]
      }
    ],
    "volume": 11816.333333333338,
    "bounds": [
      [
        -30.0,
        -10.0,
        -5.0
      ],
      [
        -9.999999999999996,
        50.0,
        5.000000000000001
      ]
    ]
  },
  "step_volume": 11816.333333333348,
  "step_fixed_volume": 11816.333333333347,
  "step_integration_error": 2.8047739569477627e-16,
  "problem": null,
  "assertions": []
}
```
