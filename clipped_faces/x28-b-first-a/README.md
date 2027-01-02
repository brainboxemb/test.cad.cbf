# x28-b-first-a

The surviving portion of either merged pocket floor must identify the same edge.

Source: CBF ARCH-EDGE-01 and SolidCraft merged-face sampling limitation

```python
from cbf import Box, Edges

plate = Box(60, 40, 10)
a = Box(20, 20, 4).move(x=20, z=4)
b = Box(20, 20, 4).move(x=28, y=15, z=4)
part = plate - b - a
model = part.chamfer(1, Edges.between(a.bottom, a.left))
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 22450,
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
        "volume": 22450.0,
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
    "volume": 22450.0,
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
  "step_volume": 22450.000000000004,
  "step_fixed_volume": 22450.000000000004,
  "step_integration_error": 2.1477362289977836e-16,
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
    "volume": 22450,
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
        "volume": 22450.0,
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
    "volume": 22450.0,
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
  "step_volume": 22450.0,
  "step_fixed_volume": 22450.000000000004,
  "step_integration_error": 2.1477362289977836e-16,
  "problem": null,
  "assertions": []
}
```
