# layout-1-sequence-16

Check the material of (a - b) & (c + d) at each x cell, including gaps.

Source: New extended case

```python
from cbf import Box

a = Box(40, 20, 10).move(x=0)
b = Box(20, 20, 10).move(x=15)
c = Box(25, 20, 10).move(x=-2.5)
d = Box(5, 20, 10).move(x=14.5)
model = (a - b) & (c + d)
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 4000,
    "bounds": [
      [
        -15,
        -10,
        -5
      ],
      [
        5,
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
        "volume": 4000.0,
        "bounds": [
          [
            -15.0,
            -10.0,
            -5.0
          ],
          [
            5.0,
            10.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 4000.0,
    "bounds": [
      [
        -15.0,
        -10.0,
        -5.0
      ],
      [
        5.0,
        10.0,
        5.0
      ]
    ]
  },
  "step_volume": 4000.0000000000014,
  "step_fixed_volume": 3999.999999999999,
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
    "volume": 4000,
    "bounds": [
      [
        -15,
        -10,
        -5
      ],
      [
        5,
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
        "volume": 3999.9999999999995,
        "bounds": [
          [
            -15.0,
            -10.0,
            -5.0
          ],
          [
            5.0,
            10.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 3999.9999999999995,
    "bounds": [
      [
        -15.0,
        -10.0,
        -5.0
      ],
      [
        5.0,
        10.0,
        5.0
      ]
    ]
  },
  "step_volume": 4000.0000000000014,
  "step_fixed_volume": 3999.999999999999,
  "step_integration_error": 2.1316282072803e-16,
  "problem": null,
  "assertions": []
}
```
