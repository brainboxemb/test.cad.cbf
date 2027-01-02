# rectangle-linked-size

All dimensions follow one size; return to the initial shape.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/issues/57

```python
from cbf import Parameter, Plane, Rectangle, Sketch

size = Parameter(80)
with Sketch(Plane.XY) as drawing:
    Rectangle(size, size / 2, radius=size / 8)

model = drawing.extrude(10)
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 31141.592653589792,
    "bounds": [
      [
        -40.0,
        -20.0,
        0
      ],
      [
        40.0,
        20.0,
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
        "volume": 31141.592653589792,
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
    "volume": 31141.592653589792,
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
  "step_volume": 31141.592653589796,
  "step_fixed_volume": 31141.592653589796,
  "step_integration_error": 2.1316282072803e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 31141.592653589792 / 31141.593 | PASS |
| size = 60 mm · [picture](solidcraft/edit-01.png) | 17517.145867644256 / 17517.146 | PASS |
| size = 160 mm · [picture](solidcraft/edit-02.png) | 124566.37061435917 / 124566.371 | PASS |
| size = 40 mm · [picture](solidcraft/edit-03.png) | 7785.398163397448 / 7785.398 | PASS |
| size = 80 mm · [picture](solidcraft/edit-04.png) | 31141.592653589792 / 31141.593 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 31141.592653589792,
    "bounds": [
      [
        -40.0,
        -20.0,
        0
      ],
      [
        40.0,
        20.0,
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
        "volume": 31141.592653589792,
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
    "volume": 31141.592653589792,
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
  "step_volume": 31141.592653589792,
  "step_fixed_volume": 31141.59265359034,
  "step_integration_error": 2.1316282072803e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 31141.592653589792 / 31141.593 | PASS |
| size = 60 mm · [picture](mitcad/edit-01.png) | 17517.14586764426 / 17517.146 | PASS |
| size = 160 mm · [picture](mitcad/edit-02.png) | 124566.37061435916 / 124566.371 | PASS |
| size = 40 mm · [picture](mitcad/edit-03.png) | 7785.398163397449 / 7785.398 | PASS |
| size = 80 mm · [picture](mitcad/edit-04.png) | 31141.592653589792 / 31141.593 | PASS |

All local probe coordinates and expected values are in result.json.
