# nested-skip-chamfer

Every retained hole is cut; skipped positions remain solid. Only the retained top rims receive a 1 mm chamfer.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/blob/cb2b15fa9f773b11454d6a43e35eeae9f8c9cacc/docs/architecture/through.md

```python
from cbf import Box, Circle, Linear, Rectangular, Sketch, Edges

plate = Box(80, 60, 10)
with Sketch(plate.top) as drill:
    Circle(d=6).at(x=-25, y=-15)

opening = drill.extrude(through_all=True)
holes = opening.pattern(Linear(3, x=15, skip=[1])).pattern(Linear(3, y=15, skip=[1]))
model = (plate - holes).chamfer(1, Edges.between(plate.top, holes.side))
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 46827.13874265981,
    "bounds": [
      [
        -40,
        -30,
        -5
      ],
      [
        40,
        30,
        5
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
        "volume": 46827.138742659816,
        "bounds": [
          [
            -40.0,
            -30.0,
            -5.0
          ],
          [
            40.0,
            30.0,
            5.000000000000014
          ]
        ]
      }
    ],
    "volume": 46827.138742659816,
    "bounds": [
      [
        -40.0,
        -30.0,
        -5.0
      ],
      [
        40.0,
        30.0,
        5.000000000000014
      ]
    ]
  },
  "step_volume": 46827.13874265981,
  "step_fixed_volume": 46827.13874265981,
  "step_integration_error": 0.00046685340802987875,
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
    "volume": 46827.13874265981,
    "bounds": [
      [
        -40,
        -30,
        -5
      ],
      [
        40,
        30,
        5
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
        "volume": 46827.13874265981,
        "bounds": [
          [
            -40.0,
            -30.0,
            -5.0
          ],
          [
            40.0,
            30.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 46827.13874265981,
    "bounds": [
      [
        -40.0,
        -30.0,
        -5.0
      ],
      [
        40.0,
        30.0,
        5.0
      ]
    ]
  },
  "step_volume": 46827.138742659736,
  "step_fixed_volume": 46827.138742659765,
  "step_integration_error": 3.978012530242221e-06,
  "problem": null,
  "assertions": []
}
```
