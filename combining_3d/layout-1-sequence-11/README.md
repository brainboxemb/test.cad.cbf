# layout-1-sequence-11

Check every rectangular material cell for (a - b) & c.

Source: New extended case

```python
from cbf import Box

a = Box(20, 16, 12).move(x=0, y=0, z=0)
b = Box(17, 15, 11).move(x=6.5, y=-4.5, z=2.5)
c = Box(17, 14, 11).move(x=-5.5, y=5, z=-3.5)
d = Box(12, 15, 20).move(x=0, y=3.5, z=0)
model = (a - b) & c
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 915,
    "bounds": [
      [
        -10,
        -2,
        -6
      ],
      [
        3,
        8,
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
        "volume": 915.0,
        "bounds": [
          [
            -10.0,
            -2.0,
            -6.0
          ],
          [
            3.0000000000000018,
            8.0,
            2.0
          ]
        ]
      }
    ],
    "volume": 915.0,
    "bounds": [
      [
        -10.0,
        -2.0,
        -6.0
      ],
      [
        3.0000000000000018,
        8.0,
        2.0
      ]
    ]
  },
  "step_volume": 915.0,
  "step_fixed_volume": 914.9999999999999,
  "step_integration_error": 3.5527136788005e-16,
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
    "volume": 915,
    "bounds": [
      [
        -10,
        -2,
        -6
      ],
      [
        3,
        8,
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
        "volume": 914.9999999999999,
        "bounds": [
          [
            -10.0,
            -2.0,
            -6.0
          ],
          [
            3.0,
            8.0,
            2.0
          ]
        ]
      }
    ],
    "volume": 914.9999999999999,
    "bounds": [
      [
        -10.0,
        -2.0,
        -6.0
      ],
      [
        3.0,
        8.0,
        2.0
      ]
    ]
  },
  "step_volume": 914.9999999999999,
  "step_fixed_volume": 915.0000000000001,
  "step_integration_error": 2.3314683517128293e-16,
  "problem": null,
  "assertions": []
}
```
