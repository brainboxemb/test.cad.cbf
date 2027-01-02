# merged-middle-slot1-z0

All surviving pieces of the merged top must be selected.

Source: New extended case

```python
from cbf import Box, Edges

left = Box(20, 20, 10).move(x=-20)
middle = Box(20, 20, 10)
right = Box(20, 20, 10).move(x=20)
part = (left + middle) + right
part = part - Box(4, 30, 4).move(z=5)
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
        30,
        10,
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
        "volume": 11816.333333333332,
        "bounds": [
          [
            -30.0,
            -10.000000000000004,
            -5.0
          ],
          [
            30.0,
            10.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 11816.333333333332,
    "bounds": [
      [
        -30.0,
        -10.000000000000004,
        -5.0
      ],
      [
        30.0,
        10.0,
        5.0
      ]
    ]
  },
  "step_volume": 11816.333333333328,
  "step_fixed_volume": 11816.333333333328,
  "step_integration_error": 5.916808265795585e-16,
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
        30,
        10,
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
        "volume": 11816.333333333336,
        "bounds": [
          [
            -30.0,
            -10.0,
            -5.0
          ],
          [
            30.0,
            10.0,
            5.000000000000003
          ]
        ]
      }
    ],
    "volume": 11816.333333333336,
    "bounds": [
      [
        -30.0,
        -10.0,
        -5.0
      ],
      [
        30.0,
        10.0,
        5.000000000000003
      ]
    ]
  },
  "step_volume": 11816.333333333341,
  "step_fixed_volume": 11816.33333333334,
  "step_integration_error": 3.55008495947735e-16,
  "problem": null,
  "assertions": []
}
```
