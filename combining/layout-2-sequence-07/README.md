# layout-2-sequence-07

Check the material of (a & b) + c at each x cell, including gaps.

Source: New extended case

```python
from cbf import Box

a = Box(40, 20, 10).move(x=0)
b = Box(16, 20, 10).move(x=0)
c = Box(24, 20, 10).move(x=14)
d = Box(4, 20, 10).move(x=-14)
model = (a & b) + c
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 6800,
    "bounds": [
      [
        -8,
        -10,
        -5
      ],
      [
        26,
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
        "volume": 6800.0,
        "bounds": [
          [
            -8.0,
            -10.0,
            -5.0
          ],
          [
            26.0,
            10.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 6800.0,
    "bounds": [
      [
        -8.0,
        -10.0,
        -5.0
      ],
      [
        26.0,
        10.0,
        5.0
      ]
    ]
  },
  "step_volume": 6800.0,
  "step_fixed_volume": 6800.000000000002,
  "step_integration_error": 2.1316282072802997e-16,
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
    "volume": 6800,
    "bounds": [
      [
        -8,
        -10,
        -5
      ],
      [
        26,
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
        "volume": 6799.999999999999,
        "bounds": [
          [
            -8.0,
            -10.0,
            -5.0
          ],
          [
            26.0,
            10.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 6799.999999999999,
    "bounds": [
      [
        -8.0,
        -10.0,
        -5.0
      ],
      [
        26.0,
        10.0,
        5.0
      ]
    ]
  },
  "step_volume": 6800.0,
  "step_fixed_volume": 6800.000000000001,
  "step_integration_error": 2.1316282072802997e-16,
  "problem": null,
  "assertions": []
}
```
