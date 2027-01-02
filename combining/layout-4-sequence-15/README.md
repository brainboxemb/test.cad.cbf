# layout-4-sequence-15

Check the material of (a - b) + (c - d) at each x cell, including gaps.

Source: New extended case

```python
from cbf import Box

a = Box(40, 20, 10).move(x=0)
b = Box(10, 20, 10).move(x=0)
c = Box(36, 20, 10).move(x=0)
d = Box(4, 20, 10).move(x=-12)
model = (a - b) + (c - d)
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 8000,
    "bounds": [
      [
        -20,
        -10,
        -5
      ],
      [
        20,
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
        "volume": 8000.0,
        "bounds": [
          [
            -20.0,
            -10.0,
            -5.0
          ],
          [
            20.0,
            10.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 8000.0,
    "bounds": [
      [
        -20.0,
        -10.0,
        -5.0
      ],
      [
        20.0,
        10.0,
        5.0
      ]
    ]
  },
  "step_volume": 8000.000000000003,
  "step_fixed_volume": 7999.999999999998,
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
    "volume": 8000,
    "bounds": [
      [
        -20,
        -10,
        -5
      ],
      [
        20,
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
        "volume": 7999.999999999999,
        "bounds": [
          [
            -20.0,
            -10.0,
            -5.0
          ],
          [
            20.0,
            10.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 7999.999999999999,
    "bounds": [
      [
        -20.0,
        -10.0,
        -5.0
      ],
      [
        20.0,
        10.0,
        5.0
      ]
    ]
  },
  "step_volume": 8000.000000000003,
  "step_fixed_volume": 7999.999999999998,
  "step_integration_error": 2.1316282072803e-16,
  "problem": null,
  "assertions": []
}
```
