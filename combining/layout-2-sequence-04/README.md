# layout-2-sequence-04

Check the material of a - (b + c) at each x cell, including gaps.

Source: New extended case

```python
from cbf import Box

a = Box(40, 20, 10).move(x=0)
b = Box(16, 20, 10).move(x=0)
c = Box(24, 20, 10).move(x=14)
d = Box(4, 20, 10).move(x=-14)
model = a - (b + c)
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 2400,
    "bounds": [
      [
        -20,
        -10,
        -5
      ],
      [
        -8,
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
        "volume": 2400.0,
        "bounds": [
          [
            -20.0,
            -10.0,
            -5.0
          ],
          [
            -8.0,
            10.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 2400.0,
    "bounds": [
      [
        -20.0,
        -10.0,
        -5.0
      ],
      [
        -8.0,
        10.0,
        5.0
      ]
    ]
  },
  "step_volume": 2400.0,
  "step_fixed_volume": 2399.9999999999995,
  "step_integration_error": 2.1316282072803e-16,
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
    "volume": 2400,
    "bounds": [
      [
        -20,
        -10,
        -5
      ],
      [
        -8,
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
        "volume": 2400.0,
        "bounds": [
          [
            -20.0,
            -10.0,
            -5.0
          ],
          [
            -8.0,
            10.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 2400.0,
    "bounds": [
      [
        -20.0,
        -10.0,
        -5.0
      ],
      [
        -8.0,
        10.0,
        5.0
      ]
    ]
  },
  "step_volume": 2400.0,
  "step_fixed_volume": 2399.9999999999995,
  "step_integration_error": 2.1316282072803e-16,
  "problem": null,
  "assertions": []
}
```
