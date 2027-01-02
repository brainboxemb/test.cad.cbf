# layout-1-sequence-03

Check every rectangular material cell for (a - b) + c.

Source: New extended case

```python
from cbf import Box

a = Box(20, 16, 12).move(x=0, y=0, z=0)
b = Box(17, 15, 11).move(x=6.5, y=-4.5, z=2.5)
c = Box(17, 14, 11).move(x=-5.5, y=5, z=-3.5)
d = Box(12, 15, 20).move(x=0, y=3.5, z=0)
model = (a - b) + c
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 4355,
    "bounds": [
      [
        -14,
        -8,
        -9
      ],
      [
        10,
        12,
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
        "volume": 4355.000000000001,
        "bounds": [
          [
            -14.0,
            -8.0,
            -9.0
          ],
          [
            10.0,
            12.0,
            6.0
          ]
        ]
      }
    ],
    "volume": 4355.000000000001,
    "bounds": [
      [
        -14.0,
        -8.0,
        -9.0
      ],
      [
        10.0,
        12.0,
        6.0
      ]
    ]
  },
  "step_volume": 4354.999999999999,
  "step_fixed_volume": 4354.999999999999,
  "step_integration_error": 3.2108879040185263e-16,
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
    "volume": 4355,
    "bounds": [
      [
        -14,
        -8,
        -9
      ],
      [
        10,
        12,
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
        "volume": 4354.999999999999,
        "bounds": [
          [
            -14.0,
            -8.0,
            -9.0
          ],
          [
            10.0,
            12.0,
            6.0
          ]
        ]
      }
    ],
    "volume": 4354.999999999999,
    "bounds": [
      [
        -14.0,
        -8.0,
        -9.0
      ],
      [
        10.0,
        12.0,
        6.0
      ]
    ]
  },
  "step_volume": 4354.999999999998,
  "step_fixed_volume": 4354.999999999999,
  "step_integration_error": 3.6355551036892555e-16,
  "problem": null,
  "assertions": []
}
```
