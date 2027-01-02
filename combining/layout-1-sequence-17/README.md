# layout-1-sequence-17

Check the material of (a + b) & (c + d) at each x cell, including gaps.

Source: New extended case

```python
from cbf import Box

a = Box(40, 20, 10).move(x=0)
b = Box(20, 20, 10).move(x=15)
c = Box(25, 20, 10).move(x=-2.5)
d = Box(5, 20, 10).move(x=14.5)
model = (a + b) & (c + d)
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 6000,
    "bounds": [
      [
        -15,
        -10,
        -5
      ],
      [
        17,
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
        "volume": 5000.0,
        "bounds": [
          [
            -15.000000000000002,
            -10.0,
            -5.0
          ],
          [
            10.0,
            10.0,
            5.0
          ]
        ]
      },
      {
        "volume": 1000.0,
        "bounds": [
          [
            12.0,
            -10.0,
            -5.0
          ],
          [
            17.0,
            10.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 6000.0,
    "bounds": [
      [
        -15.000000000000002,
        -10.0,
        -5.0
      ],
      [
        17.0,
        10.0,
        5.0
      ]
    ]
  },
  "step_volume": 6000.0,
  "step_fixed_volume": 5999.999999999999,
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
    "volume": 6000,
    "bounds": [
      [
        -15,
        -10,
        -5
      ],
      [
        17,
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
        "volume": 6000.000000000001,
        "bounds": [
          [
            -15.0,
            -10.0,
            -5.0
          ],
          [
            17.0,
            10.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 6000.000000000001,
    "bounds": [
      [
        -15.0,
        -10.0,
        -5.0
      ],
      [
        17.0,
        10.0,
        5.0
      ]
    ]
  },
  "step_volume": 6000.0,
  "step_fixed_volume": 5999.999999999999,
  "step_integration_error": 2.1316282072803e-16,
  "problem": null,
  "assertions": []
}
```
