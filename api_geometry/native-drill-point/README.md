# native-drill-point

Blind hole depth excludes the drill point.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/blob/912e46662046f0413c5a951251a4fc89e9fc38a9/api/solid/operations/drill_point.yml

```python
"""Blind holes whose drill points extend below the specified cylindrical depth."""
from cbf import Box, DrillPoint, Parameter, Type

depth = Parameter(5)
angle = Parameter(118, Type.ANGLE)
plate = Box(60, 40, 12)
model = plate.hole(plate.top, d=6, at=[(-15, 0), (15, 0)], depth=depth,
                   bottom=DrillPoint(angle))
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 28483.278793658686,
    "bounds": [
      [
        -30,
        -20,
        -6
      ],
      [
        30,
        20,
        6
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
        "volume": 28483.27879365869,
        "bounds": [
          [
            -30.0,
            -20.0,
            -6.0
          ],
          [
            30.0,
            20.0,
            6.0
          ]
        ]
      }
    ],
    "volume": 28483.27879365869,
    "bounds": [
      [
        -30.0,
        -20.0,
        -6.0
      ],
      [
        30.0,
        20.0,
        6.0
      ]
    ]
  },
  "step_volume": 28483.27879365869,
  "step_fixed_volume": 28483.27879365869,
  "step_integration_error": 5.578404927163373e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 28483.27879365869 / 28483.279 | PASS |
| depth = 7 mm · [picture](solidcraft/edit-01.png) | 28370.181458129453 / 28370.181 | PASS |
| angle = 135 deg · [picture](solidcraft/edit-02.png) | 28380.73610052545 / 28380.736 | PASS |
| depth = 3 mm · [picture](solidcraft/edit-03.png) | 28606.930771583917 / 28606.931 | PASS |
| angle = 118 deg · [picture](solidcraft/edit-04.png) | 28596.37612918792 / 28596.376 | PASS |
| depth = 5 mm · [picture](solidcraft/edit-05.png) | 28483.27879365869 / 28483.279 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 28483.278793658686,
    "bounds": [
      [
        -30,
        -20,
        -6
      ],
      [
        30,
        20,
        6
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
        "volume": 28483.278793658686,
        "bounds": [
          [
            -30.0,
            -20.0,
            -6.0
          ],
          [
            30.0,
            20.0,
            6.0
          ]
        ]
      }
    ],
    "volume": 28483.278793658686,
    "bounds": [
      [
        -30.0,
        -20.0,
        -6.0
      ],
      [
        30.0,
        20.0,
        6.0
      ]
    ]
  },
  "step_volume": 28483.278793658712,
  "step_fixed_volume": 28483.27879365871,
  "step_integration_error": 3.7695462891419474e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 28483.278793658686 / 28483.279 | PASS |
| depth = 7 mm · [picture](mitcad/edit-01.png) | 28370.181458129468 / 28370.181 | PASS |
| angle = 135 deg · [picture](mitcad/edit-02.png) | 28380.73610052545 / 28380.736 | PASS |
| depth = 3 mm · [picture](mitcad/edit-03.png) | 28606.93077158392 / 28606.931 | PASS |
| angle = 118 deg · [picture](mitcad/edit-04.png) | 28596.37612918792 / 28596.376 | PASS |
| depth = 5 mm · [picture](mitcad/edit-05.png) | 28483.278793658686 / 28483.279 | PASS |

All local probe coordinates and expected values are in result.json.
