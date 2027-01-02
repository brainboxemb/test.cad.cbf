# sketch-circle-position

place must update geometry and return to its initial value.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/issues/83

```python
from cbf import Box, Circle, Parameter, Sketch

place = Parameter(10)
plate = Box(80, 40, 10)
with Sketch(plate.top) as drill:
    Circle(d=8).at(x=place, y=place / 4)

model = plate - drill.extrude(-10)
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 31497.345175425635,
    "bounds": [
      [
        -40,
        -20,
        -5
      ],
      [
        40,
        20,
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
        "volume": 31497.34517542563,
        "bounds": [
          [
            -40.0,
            -20.0,
            -5.0
          ],
          [
            40.0,
            20.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 31497.34517542563,
    "bounds": [
      [
        -40.0,
        -20.0,
        -5.0
      ],
      [
        40.0,
        20.0,
        5.0
      ]
    ]
  },
  "step_volume": 31497.34517542563,
  "step_fixed_volume": 31497.34517542563,
  "step_integration_error": 2.1862853408003084e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 31497.34517542563 / 31497.345 | PASS |
| place = 30 mm · [picture](solidcraft/edit-01.png) | 31497.34517542563 / 31497.345 | PASS |
| place = -20 mm · [picture](solidcraft/edit-02.png) | 31497.34517542563 / 31497.345 | PASS |
| place = 10 mm · [picture](solidcraft/edit-03.png) | 31497.34517542563 / 31497.345 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 31497.345175425635,
    "bounds": [
      [
        -40,
        -20,
        -5
      ],
      [
        40,
        20,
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
        "volume": 31497.34517542563,
        "bounds": [
          [
            -40.0,
            -20.0,
            -5.0
          ],
          [
            40.0,
            20.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 31497.34517542563,
    "bounds": [
      [
        -40.0,
        -20.0,
        -5.0
      ],
      [
        40.0,
        20.0,
        5.0
      ]
    ]
  },
  "step_volume": 31497.34517542564,
  "step_fixed_volume": 31497.34517542557,
  "step_integration_error": 2.1862853408003084e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 31497.34517542563 / 31497.345 | PASS |
| place = 30 mm · [picture](mitcad/edit-01.png) | 31497.34517542563 / 31497.345 | PASS |
| place = -20 mm · [picture](mitcad/edit-02.png) | 31497.345175425642 / 31497.345 | PASS |
| place = 10 mm · [picture](mitcad/edit-03.png) | 31497.34517542563 / 31497.345 | PASS |

All local probe coordinates and expected values are in result.json.
