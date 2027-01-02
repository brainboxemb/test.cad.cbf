# mirrored-rows-explicit

Independent right-hand cuts, same hole locations, without a mirror.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/blob/cb2b15fa9f773b11454d6a43e35eeae9f8c9cacc/docs/architecture/through.md

```python
from cbf import Box, Circle, Linear, Sketch

plate = Box(80, 60, 10)
with Sketch(plate.top) as left_drill:
    Circle(d=6).at(x=-28, y=-14)
with Sketch(plate.top) as right_drill:
    Circle(d=6).at(x=4, y=-14)

left = left_drill.extrude(through_all=True).pattern(Linear(3, x=12)).pattern(Linear(2, y=28))
right = right_drill.extrude(through_all=True).pattern(Linear(3, x=12)).pattern(Linear(2, y=28))
model = plate - left - right
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 44607.07993412302,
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
        "volume": 44607.07993412305,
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
    "volume": 44607.07993412305,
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
  "step_volume": 44607.07993412305,
  "step_fixed_volume": 44607.079934123045,
  "step_integration_error": 5.654319433712954e-16,
  "problem": null,
  "assertions": []
}
```

### Actual native command evidence

The full sequence is in result.json. Engine refusals:

```json
[]
```

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 44607.07993412302,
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
        "volume": 44607.079934122994,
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
    "volume": 44607.079934122994,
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
  "step_volume": 44607.07993412306,
  "step_fixed_volume": 44607.07993412305,
  "step_integration_error": 3.7695462891419474e-16,
  "problem": null,
  "assertions": []
}
```

### Actual native command evidence

The full sequence is in result.json. Engine refusals:

```json
[]
```
