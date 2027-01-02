# x37-a-first-a

The surviving portion of either merged pocket floor must identify the same edge.

Source: CBF ARCH-EDGE-01 and SolidCraft merged-face sampling limitation

```python
from cbf import Box, Edges

plate = Box(60, 40, 10)
a = Box(20, 20, 4).move(x=20, z=4)
b = Box(20, 20, 4).move(x=37, y=15, z=4)
part = plate - a - b
model = part.chamfer(1, Edges.between(a.bottom, a.left))
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 22720,
    "bounds": [
      [
        -30,
        -20,
        -5
      ],
      [
        30,
        20,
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
        "volume": 22720.0,
        "bounds": [
          [
            -30.0,
            -20.0,
            -5.0
          ],
          [
            30.0,
            20.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 22720.0,
    "bounds": [
      [
        -30.0,
        -20.0,
        -5.0
      ],
      [
        30.0,
        20.0,
        5.0
      ]
    ]
  },
  "step_volume": 22719.999999999996,
  "step_fixed_volume": 22720.0,
  "step_integration_error": 1.2953262784141154e-15,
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
    "volume": 22720,
    "bounds": [
      [
        -30,
        -20,
        -5
      ],
      [
        30,
        20,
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
        "volume": 22720.000000000004,
        "bounds": [
          [
            -30.0,
            -20.0,
            -5.0
          ],
          [
            30.0,
            20.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 22720.000000000004,
    "bounds": [
      [
        -30.0,
        -20.0,
        -5.0
      ],
      [
        30.0,
        20.0,
        5.0
      ]
    ]
  },
  "step_volume": 22720.0,
  "step_fixed_volume": 22720.0,
  "step_integration_error": 2.284316747790509e-16,
  "problem": null,
  "assertions": []
}
```
