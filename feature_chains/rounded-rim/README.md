# rounded-rim

Radius changes must preserve the native rounded rectangle and selected upper rim.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/pull/61

```python
"""A native rounded rectangle with a finished upper perimeter."""
from cbf import Edges, Parameter, Plane, Rectangle, Sketch

radius = Parameter(10)
with Sketch(Plane.XY) as profile:
    Rectangle(80, 40, radius=radius)

plate = profile.extrude(10)
model = plate.chamfer(1, Edges.between(plate.top, plate.side))
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 31031.223924605092,
    "bounds": [
      [
        -40,
        -20,
        0
      ],
      [
        40,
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
        "volume": 31031.223924605096,
        "bounds": [
          [
            -40.0,
            -20.0,
            0.0
          ],
          [
            40.0,
            20.0,
            10.0
          ]
        ]
      }
    ],
    "volume": 31031.223924605096,
    "bounds": [
      [
        -40.0,
        -20.0,
        0.0
      ],
      [
        40.0,
        20.0,
        10.0
      ]
    ]
  },
  "step_volume": 31031.22392460509,
  "step_fixed_volume": 31031.22392460505,
  "step_integration_error": 2.1340638176250186e-16,
  "problem": null,
  "assertions": []
}
```

### Actual native feature pattern targets

```json
{
  "expected": [],
  "patterns": [],
  "errors": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 31031.223924605096 / 31031.224 | PASS |
| radius = 5 mm · [picture](solidcraft/edit-01.png) | 31670.737397680692 / 31670.737 | PASS |
| radius = 15 mm · [picture](solidcraft/edit-02.png) | 29962.506778324394 / 29962.507 | PASS |
| radius = 10 mm · [picture](solidcraft/edit-03.png) | 31031.223924605092 / 31031.224 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 31031.223924605092,
    "bounds": [
      [
        -40,
        -20,
        0
      ],
      [
        40,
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
        "volume": 31031.223924605092,
        "bounds": [
          [
            -40.0,
            -20.0,
            0.0
          ],
          [
            40.0,
            20.0,
            10.0
          ]
        ]
      }
    ],
    "volume": 31031.223924605092,
    "bounds": [
      [
        -40.0,
        -20.0,
        0.0
      ],
      [
        40.0,
        20.0,
        10.0
      ]
    ]
  },
  "step_volume": 31031.22392460464,
  "step_fixed_volume": 31031.223924605136,
  "step_integration_error": 4.268127635252484e-16,
  "problem": null,
  "assertions": []
}
```

### Actual native feature pattern targets

```json
{
  "expected": [],
  "patterns": [],
  "errors": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 31031.223924605092 / 31031.224 | PASS |
| radius = 5 mm · [picture](mitcad/edit-01.png) | 31670.737397680696 / 31670.737 | PASS |
| radius = 15 mm · [picture](mitcad/edit-02.png) | 29962.506778324383 / 29962.507 | PASS |
| radius = 10 mm · [picture](mitcad/edit-03.png) | 31031.223924605092 / 31031.224 | PASS |

All local probe coordinates and expected values are in result.json.
