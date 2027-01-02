# cross-circle

A copy turned off the sketch plane cuts the full 40 mm width, not the first 20 mm depth.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/blob/cb2b15fa9f773b11454d6a43e35eeae9f8c9cacc/docs/architecture/through.md

```python
from cbf import Axis, Box, Circle, Circular, Plane, Sketch

plate = Box(60, 40, 20)
with Sketch(Plane.XY) as drill:
    Circle(d=6).at(x=12)

opening = drill.extrude(through_all=True)
model = plate - opening.pattern(Circular(2, angle=90, axis=Axis.X, center=(0, 0, 0)))
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 46447.539967061515,
    "bounds": [
      [
        -30,
        -20,
        -10
      ],
      [
        30,
        20,
        10
      ]
    ],
    "solids": 1,
    "error": null,
    "parts": []
  },
  "measured": {
    "solids": 1,
    "parts": [
      {
        "volume": 46447.53996706151,
        "bounds": [
          [
            -30.0,
            -20.0,
            -10.0
          ],
          [
            30.0,
            20.0,
            10.0
          ]
        ]
      }
    ],
    "volume": 46447.53996706151,
    "bounds": [
      [
        -30.0,
        -20.0,
        -10.0
      ],
      [
        30.0,
        20.0,
        10.0
      ]
    ]
  },
  "step_volume": 46447.53991416053,
  "step_fixed_volume": 46447.539850848734,
  "step_integration_error": 6.499787472380828e-13,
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
    "volume": 46447.539967061515,
    "bounds": [
      [
        -30,
        -20,
        -10
      ],
      [
        30,
        20,
        10
      ]
    ],
    "solids": 1,
    "error": null,
    "parts": []
  },
  "measured": {
    "solids": 1,
    "parts": [
      {
        "volume": 46447.53996706139,
        "bounds": [
          [
            -30.0,
            -20.0,
            -10.0
          ],
          [
            30.0,
            20.0,
            10.0
          ]
        ]
      }
    ],
    "volume": 46447.53996706139,
    "bounds": [
      [
        -30.0,
        -20.0,
        -10.0
      ],
      [
        30.0,
        20.0,
        10.0
      ]
    ]
  },
  "step_volume": 46447.53996706132,
  "step_fixed_volume": 46447.53996706404,
  "step_integration_error": 6.251271930745816e-16,
  "problem": null,
  "assertions": []
}
```
