# thickness-through

Change the plate thickness in CAD; compare a through cut with a fixed 10 mm cutter.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/blob/cb2b15fa9f773b11454d6a43e35eeae9f8c9cacc/docs/architecture/through.md

```python
from cbf import Box, Circle, Linear, Parameter, Sketch

thickness = Parameter(10)
plate = Box(60, 40, thickness)
with Sketch(plate.top) as drill:
    Circle(d=6).at(x=-20)

opening = drill.extrude(through_all=True).pattern(Linear(3, x=20))
model = plate - opening
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 23151.769983530758,
    "bounds": [
      [
        -30,
        -20,
        -5.0
      ],
      [
        30,
        20,
        5.0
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
        "volume": 23151.769983530754,
        "bounds": [
          [
            -30.0,
            -20.0,
            -5.0
          ],
          [
            30.0,
            20.0,
            5.000000000000002
          ]
        ]
      }
    ],
    "volume": 23151.769983530754,
    "bounds": [
      [
        -30.0,
        -20.0,
        -5.0
      ],
      [
        30.0,
        20.0,
        5.000000000000002
      ]
    ]
  },
  "step_volume": 23151.769983530754,
  "step_fixed_volume": 23151.76998353075,
  "step_integration_error": 3.7695462891419415e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 23151.769983530754 / 23151.770 | PASS |
| thickness = 18 mm · [picture](solidcraft/edit-01.png) | 41673.185970355364 / 41673.186 | PASS |
| thickness = 6 mm · [picture](solidcraft/edit-02.png) | 13891.061990118455 / 13891.062 | PASS |
| thickness = 10 mm · [picture](solidcraft/edit-03.png) | 23151.769983530754 / 23151.770 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 23151.769983530758,
    "bounds": [
      [
        -30,
        -20,
        -5.0
      ],
      [
        30,
        20,
        5.0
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
        "volume": 23151.769983530754,
        "bounds": [
          [
            -30.0,
            -20.0,
            -5.0
          ],
          [
            30.0,
            20.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 23151.769983530754,
    "bounds": [
      [
        -30.0,
        -20.0,
        -5.0
      ],
      [
        30.0,
        20.0,
        5.0
      ]
    ]
  },
  "step_volume": 23151.769983530754,
  "step_fixed_volume": 23151.769983530776,
  "step_integration_error": 3.7695462891419415e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 23151.769983530754 / 23151.770 | PASS |
| thickness = 18 mm · [picture](mitcad/edit-01.png) | 41673.18597035537 / 41673.186 | PASS |
| thickness = 6 mm · [picture](mitcad/edit-02.png) | 13891.061990118455 / 13891.062 | PASS |
| thickness = 10 mm · [picture](mitcad/edit-03.png) | 23151.769983530754 / 23151.770 | PASS |

All local probe coordinates and expected values are in result.json.
