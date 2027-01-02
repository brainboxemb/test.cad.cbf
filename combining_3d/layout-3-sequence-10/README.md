# layout-3-sequence-10

Check every rectangular material cell for a & (b - c).

Source: New extended case

```python
from cbf import Box

a = Box(24, 24, 16).move(x=-4, y=3, z=1)
b = Box(24, 22, 13).move(x=4, y=-5, z=4.5)
c = Box(21, 14, 14).move(x=-9.5, y=2, z=-4)
d = Box(18, 22, 9).move(x=4, y=-1, z=-3.5)
model = a & (b - c)
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 2145,
    "bounds": [
      [
        -8,
        -9,
        -2
      ],
      [
        8,
        6,
        9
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
        "volume": 2145.0,
        "bounds": [
          [
            -8.0,
            -9.000000000000002,
            -2.0
          ],
          [
            8.0,
            6.0,
            9.000000000000002
          ]
        ]
      }
    ],
    "volume": 2145.0,
    "bounds": [
      [
        -8.0,
        -9.000000000000002,
        -2.0
      ],
      [
        8.0,
        6.0,
        9.000000000000002
      ]
    ]
  },
  "step_volume": 2145.0000000000005,
  "step_fixed_volume": 2145.0,
  "step_integration_error": 1.6579330501069003e-16,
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
    "volume": 2145,
    "bounds": [
      [
        -8,
        -9,
        -2
      ],
      [
        8,
        6,
        9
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
        "volume": 2144.9999999999995,
        "bounds": [
          [
            -8.0,
            -9.0,
            -2.0
          ],
          [
            8.0,
            6.0,
            9.0
          ]
        ]
      }
    ],
    "volume": 2144.9999999999995,
    "bounds": [
      [
        -8.0,
        -9.0,
        -2.0
      ],
      [
        8.0,
        6.0,
        9.0
      ]
    ]
  },
  "step_volume": 2145.0,
  "step_fixed_volume": 2145.0,
  "step_integration_error": 2.8694995098004043e-16,
  "problem": null,
  "assertions": []
}
```
