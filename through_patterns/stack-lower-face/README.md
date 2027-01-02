# stack-lower-face

Three cuts reach the intended plate or both plates, without filling the gap.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/blob/cb2b15fa9f773b11454d6a43e35eeae9f8c9cacc/docs/architecture/through.md

```python
from cbf import Box, Circle, Linear, Plane, Sketch

lower = Box(80, 60, 6).move(z=-12)
upper = Box(80, 60, 6).move(z=12)
with Sketch(lower.top) as drill:
    Circle(d=6).at(x=-20)

opening = drill.extrude(through_all=True).pattern(Linear(3, x=20))
model = (lower + upper) - opening
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 57091.061990118455,
    "bounds": [
      [
        -40,
        -30,
        -15
      ],
      [
        40,
        30,
        15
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
        "volume": 57091.06199011846,
        "bounds": [
          [
            -40.0,
            -30.0,
            -15.0
          ],
          [
            40.0,
            30.0,
            15.0
          ]
        ]
      }
    ],
    "volume": 57091.06199011846,
    "bounds": [
      [
        -40.0,
        -30.0,
        -15.0
      ],
      [
        40.0,
        30.0,
        15.0
      ]
    ]
  },
  "step_volume": 57091.061990118455,
  "step_fixed_volume": 57091.061990118455,
  "step_integration_error": 3.7695462891419415e-16,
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
    "volume": 57091.061990118455,
    "bounds": [
      [
        -40,
        -30,
        -15
      ],
      [
        40,
        30,
        15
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
        "volume": 28291.06199011845,
        "bounds": [
          [
            -40.0,
            -30.0,
            -15.0
          ],
          [
            40.0,
            30.0,
            -9.0
          ]
        ]
      },
      {
        "volume": 28800.0,
        "bounds": [
          [
            -40.0,
            -30.0,
            9.0
          ],
          [
            40.0,
            30.0,
            15.0
          ]
        ]
      }
    ],
    "volume": 57091.061990118455,
    "bounds": [
      [
        -40.0,
        -30.0,
        -15.0
      ],
      [
        40.0,
        30.0,
        15.0
      ]
    ]
  },
  "step_volume": 57091.061990118455,
  "step_fixed_volume": 57091.06199011846,
  "step_integration_error": 3.7695462891419415e-16,
  "problem": null,
  "assertions": []
}
```
