# layout-2-sequence-13

Check every rectangular material cell for (a + b) - (c + d).

Source: New extended case

```python
from cbf import Box

a = Box(40, 30, 10).move(x=0, y=0, z=0)
b = Box(10, 44, 20).move(x=0, y=0, z=0)
c = Box(27, 10, 24).move(x=1.5, y=2, z=0)
d = Box(36, 20, 10).move(x=0, y=0, z=3)
model = (a + b) - (c + d)
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 10650,
    "bounds": [
      [
        -20,
        -22,
        -10
      ],
      [
        20,
        22,
        10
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
        "volume": 10650.0,
        "bounds": [
          [
            -20.0,
            -22.0,
            -10.0
          ],
          [
            20.0,
            22.0,
            10.0
          ]
        ]
      }
    ],
    "volume": 10650.0,
    "bounds": [
      [
        -20.0,
        -22.0,
        -10.0
      ],
      [
        20.0,
        22.0,
        10.0
      ]
    ]
  },
  "step_volume": 10650.0,
  "step_fixed_volume": 10650.0,
  "step_integration_error": 7.919361760793684e-16,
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
    "volume": 10650,
    "bounds": [
      [
        -20,
        -22,
        -10
      ],
      [
        20,
        22,
        10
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
        "volume": 10650.0,
        "bounds": [
          [
            -20.0,
            -22.0,
            -10.0
          ],
          [
            20.0,
            22.0,
            10.0
          ]
        ]
      }
    ],
    "volume": 10650.0,
    "bounds": [
      [
        -20.0,
        -22.0,
        -10.0
      ],
      [
        20.0,
        22.0,
        10.0
      ]
    ]
  },
  "step_volume": 10650.000000000002,
  "step_fixed_volume": 10649.999999999996,
  "step_integration_error": 7.919361760793684e-16,
  "problem": null,
  "assertions": []
}
```
