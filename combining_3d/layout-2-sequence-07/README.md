# layout-2-sequence-07

Check every rectangular material cell for (a & b) + c.

Source: New extended case

```python
from cbf import Box

a = Box(40, 30, 10).move(x=0, y=0, z=0)
b = Box(10, 44, 20).move(x=0, y=0, z=0)
c = Box(27, 10, 24).move(x=1.5, y=2, z=0)
d = Box(36, 20, 10).move(x=0, y=0, z=3)
model = (a & b) + c
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 8480,
    "bounds": [
      [
        -12,
        -15,
        -12
      ],
      [
        15,
        15,
        12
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
        "volume": 8480.0,
        "bounds": [
          [
            -12.0,
            -15.0,
            -12.0
          ],
          [
            15.0,
            15.0,
            12.0
          ]
        ]
      }
    ],
    "volume": 8480.0,
    "bounds": [
      [
        -12.0,
        -15.0,
        -12.0
      ],
      [
        15.0,
        15.0,
        12.0
      ]
    ]
  },
  "step_volume": 8480.0,
  "step_fixed_volume": 8480.0,
  "step_integration_error": 4.3087375329641115e-16,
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
    "volume": 8480,
    "bounds": [
      [
        -12,
        -15,
        -12
      ],
      [
        15,
        15,
        12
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
        "volume": 8480.0,
        "bounds": [
          [
            -12.0,
            -15.0,
            -12.0
          ],
          [
            15.0,
            15.0,
            12.0
          ]
        ]
      }
    ],
    "volume": 8480.0,
    "bounds": [
      [
        -12.0,
        -15.0,
        -12.0
      ],
      [
        15.0,
        15.0,
        12.0
      ]
    ]
  },
  "step_volume": 8480.0,
  "step_fixed_volume": 8480.0,
  "step_integration_error": 2.3684757858670016e-16,
  "problem": null,
  "assertions": []
}
```
