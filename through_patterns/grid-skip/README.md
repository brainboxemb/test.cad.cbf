# grid-skip

Every retained hole is cut; skipped positions remain solid.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/blob/cb2b15fa9f773b11454d6a43e35eeae9f8c9cacc/docs/architecture/through.md

```python
from cbf import Box, Circle, Linear, Rectangular, Sketch

plate = Box(80, 60, 10)
with Sketch(plate.top) as drill:
    Circle(d=6).at(x=-25, y=-15)

opening = drill.extrude(through_all=True)
holes = opening.pattern(Rectangular(3, 3, x=15, y=15, skip=[(0, 0), (1, 1)]))
model = plate - holes
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 46020.79662823843,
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
        "volume": 46020.79662823844,
        "bounds": [
          [
            -40.0,
            -30.0,
            -5.0
          ],
          [
            40.0,
            30.0,
            5.000000000000002
          ]
        ]
      }
    ],
    "volume": 46020.79662823844,
    "bounds": [
      [
        -40.0,
        -30.0,
        -5.0
      ],
      [
        40.0,
        30.0,
        5.000000000000002
      ]
    ]
  },
  "step_volume": 46020.796628238444,
  "step_fixed_volume": 46020.79662823843,
  "step_integration_error": 3.769546289141946e-16,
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
    "volume": 46020.79662823843,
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
        "volume": 46020.7966282384,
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
    "volume": 46020.7966282384,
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
  "step_volume": 46020.79662823846,
  "step_fixed_volume": 46020.79662823838,
  "step_integration_error": 5.65431943371292e-16,
  "problem": null,
  "assertions": []
}
```
