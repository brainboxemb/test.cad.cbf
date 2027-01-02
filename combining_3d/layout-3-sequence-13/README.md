# layout-3-sequence-13

Check every rectangular material cell for (a + b) - (c + d).

Source: New extended case

```python
from cbf import Box

a = Box(24, 24, 16).move(x=-4, y=3, z=1)
b = Box(24, 22, 13).move(x=4, y=-5, z=4.5)
c = Box(21, 14, 14).move(x=-9.5, y=2, z=-4)
d = Box(18, 22, 9).move(x=4, y=-1, z=-3.5)
model = (a + b) - (c + d)
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 9369,
    "bounds": [
      [
        -16,
        -16,
        -7
      ],
      [
        16,
        15,
        11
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
        "volume": 9369.0,
        "bounds": [
          [
            -16.0,
            -16.0,
            -7.0
          ],
          [
            16.0,
            15.0,
            11.0
          ]
        ]
      }
    ],
    "volume": 9369.0,
    "bounds": [
      [
        -16.0,
        -16.0,
        -7.0
      ],
      [
        16.0,
        15.0,
        11.0
      ]
    ]
  },
  "step_volume": 9368.999999999996,
  "step_fixed_volume": 9368.999999999996,
  "step_integration_error": 3.80324488979493e-16,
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
    "volume": 9369,
    "bounds": [
      [
        -16,
        -16,
        -7
      ],
      [
        16,
        15,
        11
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
        "volume": 9368.999999999998,
        "bounds": [
          [
            -16.0,
            -16.0,
            -7.0
          ],
          [
            16.0,
            15.0,
            11.0
          ]
        ]
      }
    ],
    "volume": 9368.999999999998,
    "bounds": [
      [
        -16.0,
        -16.0,
        -7.0
      ],
      [
        16.0,
        15.0,
        11.0
      ]
    ]
  },
  "step_volume": 9369.0,
  "step_fixed_volume": 9368.999999999998,
  "step_integration_error": 7.218575666661772e-16,
  "problem": null,
  "assertions": []
}
```
