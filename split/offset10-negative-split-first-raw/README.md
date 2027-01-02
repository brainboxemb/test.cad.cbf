# offset10-negative-split-first-raw

Both disconnected legs must retain the selected split side, holes and finish.

Source: New extended case

```python
from cbf import Box, Cylinder, Linear, Plane, Edges

plate = Box(60, 40, 10)
slot = Box(80, 6, 20)
seed = Cylinder(d=4, h=20).move(x=-20, y=-12)
holes = seed.pattern(Linear(2, y=24))
plane = Plane.YZ.offset(-10)
part = (plate - slot).split(plane).negative - holes
model = part
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 6548.6725877128165,
    "bounds": [
      [
        -30,
        -20,
        -5
      ],
      [
        -10,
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
        "volume": 6548.672587712816,
        "bounds": [
          [
            -30.0,
            -20.0,
            -5.0
          ],
          [
            -10.0,
            20.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 6548.672587712816,
    "bounds": [
      [
        -30.0,
        -20.0,
        -5.0
      ],
      [
        -10.0,
        20.0,
        5.0
      ]
    ]
  },
  "step_volume": 6548.672587712816,
  "step_fixed_volume": 6548.672587712816,
  "step_integration_error": 8.481479150569357e-16,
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
    "volume": 6548.6725877128165,
    "bounds": [
      [
        -30,
        -20,
        -5
      ],
      [
        -10,
        20,
        5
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
        "volume": 3274.3362938564082,
        "bounds": [
          [
            -30.0,
            -20.0,
            -5.0
          ],
          [
            -10.0,
            -3.0,
            5.0
          ]
        ]
      },
      {
        "volume": 3274.3362938564082,
        "bounds": [
          [
            -30.0,
            3.0,
            -5.0
          ],
          [
            -10.0,
            20.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 6548.6725877128165,
    "bounds": [
      [
        -30.0,
        -20.0,
        -5.0
      ],
      [
        -10.0,
        20.0,
        5.0
      ]
    ]
  },
  "step_volume": 6548.672587712817,
  "step_fixed_volume": 6548.6725877128065,
  "step_integration_error": 2.537652627714643e-16,
  "problem": null,
  "assertions": []
}
```
