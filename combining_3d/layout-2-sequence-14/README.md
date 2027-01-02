# layout-2-sequence-14

Check every rectangular material cell for (a - b) & (c + d).

Source: New extended case

```python
from cbf import Box

a = Box(40, 30, 10).move(x=0, y=0, z=0)
b = Box(10, 44, 20).move(x=0, y=0, z=0)
c = Box(27, 10, 24).move(x=1.5, y=2, z=0)
d = Box(36, 20, 10).move(x=0, y=0, z=3)
model = (a - b) & (c + d)
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 4150,
    "bounds": [
      [
        -18,
        -10,
        -5
      ],
      [
        18,
        10,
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
        "volume": 4150.0,
        "bounds": [
          [
            -18.0,
            -10.0,
            -5.0
          ],
          [
            18.0,
            10.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 4150.0,
    "bounds": [
      [
        -18.0,
        -10.0,
        -5.0
      ],
      [
        18.0,
        10.0,
        5.0
      ]
    ]
  },
  "step_volume": 4150.0,
  "step_fixed_volume": 4150.0,
  "step_integration_error": 1.903239470785983e-16,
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
    "volume": 4150,
    "bounds": [
      [
        -18,
        -10,
        -5
      ],
      [
        18,
        10,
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
        "volume": 4149.999999999999,
        "bounds": [
          [
            -18.0,
            -10.0,
            -5.0
          ],
          [
            18.0,
            10.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 4149.999999999999,
    "bounds": [
      [
        -18.0,
        -10.0,
        -5.0
      ],
      [
        18.0,
        10.0,
        5.0
      ]
    ]
  },
  "step_volume": 4150.0,
  "step_fixed_volume": 4150.0,
  "step_integration_error": 2.5077978909179996e-16,
  "problem": null,
  "assertions": []
}
```
