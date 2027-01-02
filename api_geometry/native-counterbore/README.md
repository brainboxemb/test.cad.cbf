# native-counterbore

Counterbore depth and both diameters are independent.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/blob/912e46662046f0413c5a951251a4fc89e9fc38a9/api/solid/operations/counterbore.yml

```python
"""Native flat-bottomed counterbores with independent diameter and depth edits."""
from cbf import Box, Counterbore, Parameter

bore_d = Parameter(5)
head_d = Parameter(10)
head_depth = Parameter(2.5)
plate = Box(60, 40, 12)
model = plate.hole(plate.top, d=bore_d, at=[(-15, 0), (15, 0)],
                   head=Counterbore(head_d, depth=head_depth))
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 28034.236790687486,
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
        "volume": 28034.236790687482,
        "bounds": [
          [
            -30.0,
            -20.0,
            -6.000000000000001
          ],
          [
            30.0,
            20.0,
            6.0
          ]
        ]
      }
    ],
    "volume": 28034.236790687482,
    "bounds": [
      [
        -30.0,
        -20.0,
        -6.000000000000001
      ],
      [
        30.0,
        20.0,
        6.0
      ]
    ]
  },
  "step_volume": 28034.236790687497,
  "step_fixed_volume": 28034.236790687486,
  "step_integration_error": 4.561430262978062e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 28034.236790687482 / 28034.237 | PASS |
| head_d = 12 mm · [picture](solidcraft/edit-01.png) | 27861.449194740053 / 27861.449 | PASS |
| head_depth = 4 mm · [picture](solidcraft/edit-02.png) | 27581.062050407163 / 27581.062 | PASS |
| bore_d = 6 mm · [picture](solidcraft/edit-03.png) | 27442.831973649212 / 27442.832 | PASS |
| bore_d = 5 mm · [picture](solidcraft/edit-04.png) | 27581.062050407163 / 27581.062 | PASS |
| head_depth = 2.5 mm · [picture](solidcraft/edit-05.png) | 27861.449194740053 / 27861.449 | PASS |
| head_d = 10 mm · [picture](solidcraft/edit-06.png) | 28034.236790687482 / 28034.237 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 28034.236790687486,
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
        "volume": 28034.236790687493,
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
    "volume": 28034.236790687493,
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
  "step_volume": 28034.236790687493,
  "step_fixed_volume": 28034.23679068747,
  "step_integration_error": 4.202835562317788e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 28034.236790687493 / 28034.237 | PASS |
| head_d = 12 mm · [picture](mitcad/edit-01.png) | 27861.44919474005 / 27861.449 | PASS |
| head_depth = 4 mm · [picture](mitcad/edit-02.png) | 27581.062050407167 / 27581.062 | PASS |
| bore_d = 6 mm · [picture](mitcad/edit-03.png) | 27442.831973649216 / 27442.832 | PASS |
| bore_d = 5 mm · [picture](mitcad/edit-04.png) | 27581.062050407167 / 27581.062 | PASS |
| head_depth = 2.5 mm · [picture](mitcad/edit-05.png) | 27861.44919474005 / 27861.449 | PASS |
| head_d = 10 mm · [picture](mitcad/edit-06.png) | 28034.236790687493 / 28034.237 | PASS |

All local probe coordinates and expected values are in result.json.
