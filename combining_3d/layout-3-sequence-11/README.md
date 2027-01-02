# layout-3-sequence-11

Check every rectangular material cell for (a - b) & c.

Source: New extended case

```python
from cbf import Box

a = Box(24, 24, 16).move(x=-4, y=3, z=1)
b = Box(24, 22, 13).move(x=4, y=-5, z=4.5)
c = Box(21, 14, 14).move(x=-9.5, y=2, z=-4)
d = Box(18, 22, 9).move(x=4, y=-1, z=-3.5)
model = (a - b) & c
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 1885,
    "bounds": [
      [
        -16,
        -5,
        -7
      ],
      [
        1,
        9,
        3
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
        "volume": 1885.0000000000002,
        "bounds": [
          [
            -16.0,
            -5.0,
            -7.0
          ],
          [
            1.0,
            9.0,
            3.0
          ]
        ]
      }
    ],
    "volume": 1885.0000000000002,
    "bounds": [
      [
        -16.0,
        -5.0,
        -7.0
      ],
      [
        1.0,
        9.0,
        3.0
      ]
    ]
  },
  "step_volume": 1884.9999999999998,
  "step_fixed_volume": 1884.9999999999998,
  "step_integration_error": 8.439704440589422e-17,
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
    "volume": 1885,
    "bounds": [
      [
        -16,
        -5,
        -7
      ],
      [
        1,
        9,
        3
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
        "volume": 1884.9999999999998,
        "bounds": [
          [
            -16.0,
            -5.0,
            -7.0
          ],
          [
            1.0,
            9.0,
            3.0
          ]
        ]
      }
    ],
    "volume": 1884.9999999999998,
    "bounds": [
      [
        -16.0,
        -5.0,
        -7.0
      ],
      [
        1.0,
        9.0,
        3.0
      ]
    ]
  },
  "step_volume": 1885.0,
  "step_fixed_volume": 1884.9999999999998,
  "step_integration_error": 1.8567349769296734e-16,
  "problem": null,
  "assertions": []
}
```
