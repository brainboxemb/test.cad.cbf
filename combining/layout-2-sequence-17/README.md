# layout-2-sequence-17

Check the material of (a + b) & (c + d) at each x cell, including gaps.

Source: New extended case

```python
from cbf import Box

a = Box(40, 20, 10).move(x=0)
b = Box(16, 20, 10).move(x=0)
c = Box(24, 20, 10).move(x=14)
d = Box(4, 20, 10).move(x=-14)
model = (a + b) & (c + d)
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 4400,
    "bounds": [
      [
        -16,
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
    "solids": 2,
    "parts": [
      {
        "volume": 3600.0,
        "bounds": [
          [
            2.0,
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
      {
        "volume": 800.0,
        "bounds": [
          [
            -16.0,
            -10.0,
            -5.0
          ],
          [
            -12.0,
            10.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 4400.0,
    "bounds": [
      [
        -16.0,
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
  "step_volume": 4400.0,
  "step_fixed_volume": 4400.0,
  "step_integration_error": 2.368475785867001e-16,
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
    "volume": 4400,
    "bounds": [
      [
        -16,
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
        "volume": 4400.0,
        "bounds": [
          [
            -16.0,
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
    "volume": 4400.0,
    "bounds": [
      [
        -16.0,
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
  "step_volume": 4400.0,
  "step_fixed_volume": 4400.0,
  "step_integration_error": 2.368475785867001e-16,
  "problem": null,
  "assertions": []
}
```
