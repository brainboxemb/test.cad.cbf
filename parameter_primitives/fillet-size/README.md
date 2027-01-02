# fillet-size

rounding must update geometry and return to its initial value.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/issues/83

```python
from cbf import Axis, Box, Edges, Parameter

rounding = Parameter(3)
plate = Box(40, 30, 10)
model = plate.fillet(rounding, Edges.along(Axis.Z))
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 11922.743338823082,
    "bounds": [
      [
        -20,
        -15,
        -5
      ],
      [
        20,
        15,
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
        "volume": 11922.74333882308,
        "bounds": [
          [
            -20.0,
            -15.0,
            -5.0
          ],
          [
            20.0,
            15.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 11922.74333882308,
    "bounds": [
      [
        -20.0,
        -15.0,
        -5.0
      ],
      [
        20.0,
        15.0,
        5.0
      ]
    ]
  },
  "step_volume": 11922.743338823078,
  "step_fixed_volume": 11922.743338823078,
  "step_integration_error": 1.7163525380318124e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 11922.74333882308 / 11922.743 | PASS |
| rounding = 6 mm · [picture](solidcraft/edit-01.png) | 11690.973355292326 / 11690.973 | PASS |
| rounding = 1 mm · [picture](solidcraft/edit-02.png) | 11991.415926535898 / 11991.416 | PASS |
| rounding = 3 mm · [picture](solidcraft/edit-03.png) | 11922.74333882308 / 11922.743 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 11922.743338823082,
    "bounds": [
      [
        -20,
        -15,
        -5
      ],
      [
        20,
        15,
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
        "volume": 11922.743338823082,
        "bounds": [
          [
            -20.0,
            -15.0,
            -5.0
          ],
          [
            20.0,
            15.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 11922.743338823082,
    "bounds": [
      [
        -20.0,
        -15.0,
        -5.0
      ],
      [
        20.0,
        15.0,
        5.0
      ]
    ]
  },
  "step_volume": 11922.743338823146,
  "step_fixed_volume": 11922.743338823144,
  "step_integration_error": 2.1316282072803e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 11922.743338823082 / 11922.743 | PASS |
| rounding = 6 mm · [picture](mitcad/edit-01.png) | 11690.973355292324 / 11690.973 | PASS |
| rounding = 1 mm · [picture](mitcad/edit-02.png) | 11991.415926535898 / 11991.416 | PASS |
| rounding = 3 mm · [picture](mitcad/edit-03.png) | 11922.743338823082 / 11922.743 | PASS |

All local probe coordinates and expected values are in result.json.
