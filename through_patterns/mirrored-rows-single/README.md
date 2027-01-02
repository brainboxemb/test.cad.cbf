# mirrored-rows-single

Does a single through-cut row mirror correctly?

Source: https://github.com/brainboxemb/lib.py.cad.cbf/blob/cb2b15fa9f773b11454d6a43e35eeae9f8c9cacc/docs/architecture/through.md

```python
from cbf import Box, Circle, Linear, Plane, Sketch

plate = Box(80, 60, 10)
with Sketch(plate.top) as drill:
    Circle(d=6).at(x=-28, y=-14)

row = drill.extrude(through_all=True).pattern(Linear(3, x=12))
model = plate - row - row.mirror(Plane.YZ)
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 46303.539967061515,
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
        "volume": 46303.53996706152,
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
    "volume": 46303.53996706152,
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
  "step_volume": 46303.53996706152,
  "step_fixed_volume": 46303.53996706152,
  "step_integration_error": 5.654319433712924e-16,
  "problem": null,
  "assertions": []
}
```

### Actual native command evidence

The full sequence is in result.json. Engine refusals:

```json
[]
```

## mitcad: UNEXPECTED PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

Finding: [QF-004-SINGLE](../../findings.md) · documented · raw result: passed

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 46303.539967061515,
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
        "volume": 46303.5399670615,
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
    "volume": 46303.5399670615,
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
  "step_volume": 46303.539967061355,
  "step_fixed_volume": 46303.539967061166,
  "step_integration_error": 3.769546289141937e-16,
  "problem": null,
  "assertions": []
}
```

### Actual native command evidence

The full sequence is in result.json. Engine refusals:

```json
[]
```
