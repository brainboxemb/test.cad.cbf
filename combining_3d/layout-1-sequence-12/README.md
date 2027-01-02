# layout-1-sequence-12

Check every rectangular material cell for a & b & c.

Source: New extended case

```python
from cbf import Box

a = Box(20, 16, 12).move(x=0, y=0, z=0)
b = Box(17, 15, 11).move(x=6.5, y=-4.5, z=2.5)
c = Box(17, 14, 11).move(x=-5.5, y=5, z=-3.5)
d = Box(12, 15, 20).move(x=0, y=3.5, z=0)
model = a & b & c
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 125,
    "bounds": [
      [
        -2,
        -2,
        -3
      ],
      [
        3,
        3,
        2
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
        "volume": 125.0,
        "bounds": [
          [
            -2.0,
            -2.0,
            -3.0
          ],
          [
            3.0000000000000018,
            3.0,
            2.0
          ]
        ]
      }
    ],
    "volume": 125.0,
    "bounds": [
      [
        -2.0,
        -2.0,
        -3.0
      ],
      [
        3.0000000000000018,
        3.0,
        2.0
      ]
    ]
  },
  "step_volume": 125.00000000000006,
  "step_fixed_volume": 124.99999999999997,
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
    "volume": 125,
    "bounds": [
      [
        -2,
        -2,
        -3
      ],
      [
        3,
        3,
        2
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
        "volume": 124.99999999999999,
        "bounds": [
          [
            -2.0,
            -2.0,
            -3.0
          ],
          [
            3.0,
            3.0,
            2.0
          ]
        ]
      }
    ],
    "volume": 124.99999999999999,
    "bounds": [
      [
        -2.0,
        -2.0,
        -3.0
      ],
      [
        3.0,
        3.0,
        2.0
      ]
    ]
  },
  "step_volume": 125.00000000000004,
  "step_fixed_volume": 124.99999999999997,
  "step_integration_error": 2.1316282072803e-16,
  "problem": null,
  "assertions": []
}
```
