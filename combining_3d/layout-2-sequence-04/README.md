# layout-2-sequence-04

Check every rectangular material cell for a - (b + c).

Source: New extended case

```python
from cbf import Box

a = Box(40, 30, 10).move(x=0, y=0, z=0)
b = Box(10, 44, 20).move(x=0, y=0, z=0)
c = Box(27, 10, 24).move(x=1.5, y=2, z=0)
d = Box(36, 20, 10).move(x=0, y=0, z=3)
model = a - (b + c)
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 7300,
    "bounds": [
      [
        -20,
        -15,
        -5
      ],
      [
        20,
        15,
        5
      ]
    ],
    "solids": null,
    "error": null,
    "parts": []
  },
  "measured": {
    "solids": 2,
    "parts": [
      {
        "volume": 3799.999999999999,
        "bounds": [
          [
            -20.0,
            -15.0,
            -5.0
          ],
          [
            -5.0,
            15.0,
            5.0
          ]
        ]
      },
      {
        "volume": 3500.0,
        "bounds": [
          [
            5.0,
            -15.0,
            -5.0
          ],
          [
            20.0,
            15.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 7299.999999999999,
    "bounds": [
      [
        -20.0,
        -15.0,
        -5.0
      ],
      [
        20.0,
        15.0,
        5.0
      ]
    ]
  },
  "step_volume": 7300.0,
  "step_fixed_volume": 7299.999999999999,
  "step_integration_error": 5.075305255429286e-16,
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
    "volume": 7300,
    "bounds": [
      [
        -20,
        -15,
        -5
      ],
      [
        20,
        15,
        5
      ]
    ],
    "solids": null,
    "error": null,
    "parts": []
  },
  "measured": {
    "solids": 2,
    "parts": [
      {
        "volume": 3800.0,
        "bounds": [
          [
            -20.0,
            -15.0,
            -5.0
          ],
          [
            -5.0,
            15.0,
            5.0
          ]
        ]
      },
      {
        "volume": 3500.0,
        "bounds": [
          [
            5.0,
            -15.0,
            -5.0
          ],
          [
            20.0,
            15.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 7300.0,
    "bounds": [
      [
        -20.0,
        -15.0,
        -5.0
      ],
      [
        20.0,
        15.0,
        5.0
      ]
    ]
  },
  "step_volume": 7300.0,
  "step_fixed_volume": 7299.999999999998,
  "step_integration_error": 1.7053025658242407e-16,
  "problem": null,
  "assertions": []
}
```
