# layout-3-sequence-15

Check every rectangular material cell for (a + b) & (c + d).

Source: New extended case

```python
from cbf import Box

a = Box(24, 24, 16).move(x=-4, y=3, z=1)
b = Box(24, 22, 13).move(x=4, y=-5, z=4.5)
c = Box(21, 14, 14).move(x=-9.5, y=2, z=-4)
d = Box(18, 22, 9).move(x=4, y=-1, z=-3.5)
model = (a + b) & (c + d)
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 4071,
    "bounds": [
      [
        -16,
        -12,
        -7
      ],
      [
        13,
        10,
        3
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
        "volume": 4071.0,
        "bounds": [
          [
            -16.0,
            -12.0,
            -7.0
          ],
          [
            13.0,
            10.0,
            3.0
          ]
        ]
      }
    ],
    "volume": 4071.0,
    "bounds": [
      [
        -16.0,
        -12.0,
        -7.0
      ],
      [
        13.0,
        10.0,
        3.0
      ]
    ]
  },
  "step_volume": 4070.9999999999995,
  "step_fixed_volume": 4071.0,
  "step_integration_error": 3.6393652319419763e-16,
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
    "volume": 4071,
    "bounds": [
      [
        -16,
        -12,
        -7
      ],
      [
        13,
        10,
        3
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
        "volume": 4070.999999999999,
        "bounds": [
          [
            -16.0,
            -12.0,
            -7.0
          ],
          [
            13.0,
            10.0,
            3.0
          ]
        ]
      }
    ],
    "volume": 4070.999999999999,
    "bounds": [
      [
        -16.0,
        -12.0,
        -7.0
      ],
      [
        13.0,
        10.0,
        3.0
      ]
    ]
  },
  "step_volume": 4071.0000000000005,
  "step_fixed_volume": 4070.9999999999995,
  "step_integration_error": 1.0410277291368898e-15,
  "problem": null,
  "assertions": []
}
```
