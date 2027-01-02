# layout-3-sequence-03

Check every rectangular material cell for (a - b) + c.

Source: New extended case

```python
from cbf import Box

a = Box(24, 24, 16).move(x=-4, y=3, z=1)
b = Box(24, 22, 13).move(x=4, y=-5, z=4.5)
c = Box(21, 14, 14).move(x=-9.5, y=2, z=-4)
d = Box(18, 22, 9).move(x=4, y=-1, z=-3.5)
model = (a - b) + c
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 8807,
    "bounds": [
      [
        -20,
        -9,
        -11
      ],
      [
        8,
        15,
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
        "volume": 8807.0,
        "bounds": [
          [
            -20.0,
            -9.0,
            -11.0
          ],
          [
            8.0,
            15.0,
            9.0
          ]
        ]
      }
    ],
    "volume": 8807.0,
    "bounds": [
      [
        -20.0,
        -9.0,
        -11.0
      ],
      [
        8.0,
        15.0,
        9.0
      ]
    ]
  },
  "step_volume": 8806.999999999998,
  "step_fixed_volume": 8806.999999999998,
  "step_integration_error": 5.734518926689333e-16,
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
    "volume": 8807,
    "bounds": [
      [
        -20,
        -9,
        -11
      ],
      [
        8,
        15,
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
        "volume": 8806.999999999998,
        "bounds": [
          [
            -20.0,
            -9.0,
            -11.0
          ],
          [
            8.0,
            15.0,
            9.0
          ]
        ]
      }
    ],
    "volume": 8806.999999999998,
    "bounds": [
      [
        -20.0,
        -9.0,
        -11.0
      ],
      [
        8.0,
        15.0,
        9.0
      ]
    ]
  },
  "step_volume": 8806.999999999998,
  "step_fixed_volume": 8806.999999999998,
  "step_integration_error": 4.300889195017e-16,
  "problem": null,
  "assertions": []
}
```
