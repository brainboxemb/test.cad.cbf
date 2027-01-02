# layout-2-sequence-11

Check every rectangular material cell for (a - b) & c.

Source: New extended case

```python
from cbf import Box

a = Box(40, 30, 10).move(x=0, y=0, z=0)
b = Box(10, 44, 20).move(x=0, y=0, z=0)
c = Box(27, 10, 24).move(x=1.5, y=2, z=0)
d = Box(36, 20, 10).move(x=0, y=0, z=3)
model = (a - b) & c
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 1700,
    "bounds": [
      [
        -12,
        -3,
        -5
      ],
      [
        15,
        7,
        5
      ]
    ],
    "solids": null,
    "error": null,
    "parts": []
  },
  "measured": {
    "solids": 1,
    "parts": [
      {
        "volume": 1700.0000000000002,
        "bounds": [
          [
            -12.0,
            -3.0000000000000036,
            -5.0
          ],
          [
            15.0,
            7.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 1700.0000000000002,
    "bounds": [
      [
        -12.0,
        -3.0000000000000036,
        -5.0
      ],
      [
        15.0,
        7.0,
        5.0
      ]
    ]
  },
  "step_volume": 1700.0000000000005,
  "step_fixed_volume": 1700.0,
  "step_integration_error": 2.1316282072803017e-16,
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
    "volume": 1700,
    "bounds": [
      [
        -12,
        -3,
        -5
      ],
      [
        15,
        7,
        5
      ]
    ],
    "solids": null,
    "error": null,
    "parts": []
  },
  "measured": {
    "solids": 1,
    "parts": [
      {
        "volume": 1700.0000000000002,
        "bounds": [
          [
            -12.0,
            -3.0,
            -5.0
          ],
          [
            15.0,
            7.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 1700.0000000000002,
    "bounds": [
      [
        -12.0,
        -3.0,
        -5.0
      ],
      [
        15.0,
        7.0,
        5.0
      ]
    ]
  },
  "step_volume": 1700.0000000000005,
  "step_fixed_volume": 1699.9999999999998,
  "step_integration_error": 2.1316282072803e-16,
  "problem": null,
  "assertions": []
}
```
