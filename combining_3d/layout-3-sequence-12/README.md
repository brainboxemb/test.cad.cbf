# layout-3-sequence-12

Check every rectangular material cell for a & b & c.

Source: New extended case

```python
from cbf import Box

a = Box(24, 24, 16).move(x=-4, y=3, z=1)
b = Box(24, 22, 13).move(x=4, y=-5, z=4.5)
c = Box(21, 14, 14).move(x=-9.5, y=2, z=-4)
d = Box(18, 22, 9).move(x=4, y=-1, z=-3.5)
model = a & b & c
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 495,
    "bounds": [
      [
        -8,
        -5,
        -2
      ],
      [
        1,
        6,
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
        "volume": 494.99999999999994,
        "bounds": [
          [
            -8.0,
            -5.0,
            -2.0
          ],
          [
            1.0,
            6.0,
            3.0
          ]
        ]
      }
    ],
    "volume": 494.99999999999994,
    "bounds": [
      [
        -8.0,
        -5.0,
        -2.0
      ],
      [
        1.0,
        6.0,
        3.0
      ]
    ]
  },
  "step_volume": 495.0,
  "step_fixed_volume": 495.0,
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
    "volume": 495,
    "bounds": [
      [
        -8,
        -5,
        -2
      ],
      [
        1,
        6,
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
        "volume": 495.0,
        "bounds": [
          [
            -8.0,
            -5.0,
            -2.0
          ],
          [
            1.0,
            6.0,
            3.0
          ]
        ]
      }
    ],
    "volume": 495.0,
    "bounds": [
      [
        -8.0,
        -5.0,
        -2.0
      ],
      [
        1.0,
        6.0,
        3.0
      ]
    ]
  },
  "step_volume": 495.0,
  "step_fixed_volume": 495.0,
  "step_integration_error": 2.368475785867001e-16,
  "problem": null,
  "assertions": []
}
```
