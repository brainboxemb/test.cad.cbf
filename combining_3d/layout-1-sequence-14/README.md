# layout-1-sequence-14

Check every rectangular material cell for (a - b) & (c + d).

Source: New extended case

```python
from cbf import Box

a = Box(20, 16, 12).move(x=0, y=0, z=0)
b = Box(17, 15, 11).move(x=6.5, y=-4.5, z=2.5)
c = Box(17, 14, 11).move(x=-5.5, y=5, z=-3.5)
d = Box(12, 15, 20).move(x=0, y=3.5, z=0)
model = (a - b) & (c + d)
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 1544,
    "bounds": [
      [
        -10,
        -4,
        -6
      ],
      [
        6,
        8,
        6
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
        "volume": 1544.0,
        "bounds": [
          [
            -10.0,
            -4.0,
            -6.0
          ],
          [
            6.0,
            8.0,
            6.0
          ]
        ]
      }
    ],
    "volume": 1544.0,
    "bounds": [
      [
        -10.0,
        -4.0,
        -6.0
      ],
      [
        6.0,
        8.0,
        6.0
      ]
    ]
  },
  "step_volume": 1544.0000000000002,
  "step_fixed_volume": 1544.0,
  "step_integration_error": 3.759485374392064e-16,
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
    "volume": 1544,
    "bounds": [
      [
        -10,
        -4,
        -6
      ],
      [
        6,
        8,
        6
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
        "volume": 1544.0000000000002,
        "bounds": [
          [
            -10.0,
            -4.0,
            -6.0
          ],
          [
            6.0,
            8.0,
            6.0
          ]
        ]
      }
    ],
    "volume": 1544.0000000000002,
    "bounds": [
      [
        -10.0,
        -4.0,
        -6.0
      ],
      [
        6.0,
        8.0,
        6.0
      ]
    ]
  },
  "step_volume": 1543.9999999999998,
  "step_fixed_volume": 1544.0000000000002,
  "step_integration_error": 2.3129646346357434e-16,
  "problem": null,
  "assertions": []
}
```
