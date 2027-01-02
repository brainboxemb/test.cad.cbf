# native-countersink

Two countersinks follow head diameter and angle.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/blob/912e46662046f0413c5a951251a4fc89e9fc38a9/api/solid/operations/countersink.yml

```python
"""Two native countersunk holes with editable head diameter and angle."""
from cbf import Box, Countersink, Parameter, Type

head_d = Parameter(10)
angle = Parameter(90, Type.ANGLE)
plate = Box(60, 40, 12)
model = plate.hole(plate.top, d=5, at=[(-15, 0), (15, 0)],
                   head=Countersink(head_d, angle=angle))
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 28197.861408061955,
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
        "volume": 28197.86140806195,
        "bounds": [
          [
            -30.0,
            -20.0,
            -6.000000000000001
          ],
          [
            30.0,
            20.0,
            6.000000000000006
          ]
        ]
      }
    ],
    "volume": 28197.86140806195,
    "bounds": [
      [
        -30.0,
        -20.0,
        -6.000000000000001
      ],
      [
        30.0,
        20.0,
        6.000000000000006
      ]
    ]
  },
  "step_volume": 28197.861409212594,
  "step_fixed_volume": 28197.861387799712,
  "step_integration_error": 8.796056074908278e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 28197.86140806195 / 28197.861 | PASS |
| head_d = 12 mm · [picture](solidcraft/edit-01.png) | 28046.541361914045 / 28046.541 | PASS |
| angle = 120 deg · [picture](solidcraft/edit-02.png) | 28165.821459074494 / 28165.821 | PASS |
| head_d = 8 mm · [picture](solidcraft/edit-03.png) | 28304.27481054437 / 28304.275 | PASS |
| angle = 90 deg · [picture](solidcraft/edit-04.png) | 28286.349601138067 / 28286.350 | PASS |
| head_d = 10 mm · [picture](solidcraft/edit-05.png) | 28197.86140806195 / 28197.861 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 28197.861408061955,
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
        "volume": 28197.86140806195,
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
    "volume": 28197.86140806195,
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
  "step_volume": 28197.861408061774,
  "step_fixed_volume": 28197.861408061777,
  "step_integration_error": 1.759211350434454e-15,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 28197.86140806195 / 28197.861 | PASS |
| head_d = 12 mm · [picture](mitcad/edit-01.png) | 28046.541361914053 / 28046.541 | PASS |
| angle = 120 deg · [picture](mitcad/edit-02.png) | 28165.82145907449 / 28165.821 | PASS |
| head_d = 8 mm · [picture](mitcad/edit-03.png) | 28304.274810544364 / 28304.275 | PASS |
| angle = 90 deg · [picture](mitcad/edit-04.png) | 28286.349601138063 / 28286.350 | PASS |
| head_d = 10 mm · [picture](mitcad/edit-05.png) | 28197.86140806195 / 28197.861 | PASS |

All local probe coordinates and expected values are in result.json.
