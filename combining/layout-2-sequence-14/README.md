# layout-2-sequence-14

Check the material of (a + b) - (c + d) at each x cell, including gaps.

Source: New extended case

```python
from cbf import Box

a = Box(40, 20, 10).move(x=0)
b = Box(16, 20, 10).move(x=0)
c = Box(24, 20, 10).move(x=14)
d = Box(4, 20, 10).move(x=-14)
model = (a + b) - (c + d)
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 3600,
    "bounds": [
      [
        -20,
        -10,
        -5
      ],
      [
        2,
        10,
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
        "volume": 2800.0,
        "bounds": [
          [
            -12.0,
            -10.0,
            -5.0
          ],
          [
            2.0,
            10.0,
            5.0
          ]
        ]
      },
      {
        "volume": 800.0,
        "bounds": [
          [
            -20.0,
            -10.0,
            -5.0
          ],
          [
            -16.0,
            10.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 3600.0,
    "bounds": [
      [
        -20.0,
        -10.0,
        -5.0
      ],
      [
        2.0,
        10.0,
        5.0
      ]
    ]
  },
  "step_volume": 3600.000000000001,
  "step_fixed_volume": 3599.999999999999,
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
    "volume": 3600,
    "bounds": [
      [
        -20,
        -10,
        -5
      ],
      [
        2,
        10,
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
        "volume": 800.0000000000001,
        "bounds": [
          [
            -20.0,
            -10.0,
            -5.0
          ],
          [
            -16.0,
            10.0,
            5.0
          ]
        ]
      },
      {
        "volume": 2800.000000000001,
        "bounds": [
          [
            -12.0,
            -10.0,
            -5.0
          ],
          [
            2.0,
            10.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 3600.000000000001,
    "bounds": [
      [
        -20.0,
        -10.0,
        -5.0
      ],
      [
        2.0,
        10.0,
        5.0
      ]
    ]
  },
  "step_volume": 3600.000000000001,
  "step_fixed_volume": 3599.999999999999,
  "step_integration_error": 2.1316282072803e-16,
  "problem": null,
  "assertions": []
}
```
