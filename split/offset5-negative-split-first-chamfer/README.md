# offset5-negative-split-first-chamfer

Both disconnected legs must retain the selected split side, holes and finish.

Source: New extended case

```python
from cbf import Box, Cylinder, Linear, Plane, Edges

plate = Box(60, 40, 10)
slot = Box(80, 6, 20)
seed = Cylinder(d=4, h=20).move(x=-20, y=-12)
holes = seed.pattern(Linear(2, y=24))
plane = Plane.YZ.offset(-5)
part = (plate - slot).split(plane).negative - holes
model = part.chamfer(1, Edges.between(plate.top, holes.side))
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 8234.011821996066,
    "bounds": [
      [
        -30,
        -20,
        -5
      ],
      [
        -5,
        20,
        5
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
        "volume": 8234.011821996064,
        "bounds": [
          [
            -30.0,
            -20.0,
            -5.0
          ],
          [
            -4.999999999999993,
            20.0,
            5.000000000000038
          ]
        ]
      }
    ],
    "volume": 8234.011821996064,
    "bounds": [
      [
        -30.0,
        -20.0,
        -5.0
      ],
      [
        -4.999999999999993,
        20.0,
        5.000000000000038
      ]
    ]
  },
  "step_volume": 8234.011821996064,
  "step_fixed_volume": 8234.011821996064,
  "step_integration_error": 4.705582807920849e-16,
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
    "volume": 8234.011821996066,
    "bounds": [
      [
        -30,
        -20,
        -5
      ],
      [
        -5,
        20,
        5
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
        "volume": 8234.011821996064,
        "bounds": [
          [
            -30.0,
            -20.0,
            -5.0
          ],
          [
            -5.0,
            20.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 8234.011821996064,
    "bounds": [
      [
        -30.0,
        -20.0,
        -5.0
      ],
      [
        -5.0,
        20.0,
        5.0
      ]
    ]
  },
  "step_volume": 8234.01182199603,
  "step_fixed_volume": 8234.011821996024,
  "step_integration_error": 4.705582807931135e-16,
  "problem": null,
  "assertions": []
}
```
