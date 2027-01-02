# symmetric-cut

Apply three linked sketch circles in one symmetric cut

Source: https://github.com/brainboxemb/lib.py.cad.cbpf/issues/1203

```python
"""Apply one linked circle pattern as a symmetric cut."""

from cbf import Box, Circle, Linear, Parameter, Plane, Sketch

diameter_mm = Parameter(4)
length_mm = Parameter(40)
pitch_mm = Parameter(8)

with Sketch(Plane.XZ) as ribs:
    Circle(d=diameter_mm).at(x=-20).pattern(
        Linear(3, y=pitch_mm, centered=True)
    )

stock = Box(40, 60, 40)
model = stock - ribs.extrude(length_mm, centered=True)
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 95246.01776313844,
    "bounds": [
      [
        -20,
        -30,
        -20
      ],
      [
        20,
        30,
        20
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
        "volume": 95246.01776313846,
        "bounds": [
          [
            -20.0,
            -30.0,
            -20.0
          ],
          [
            20.0,
            30.0,
            20.0
          ]
        ]
      }
    ],
    "volume": 95246.01776313846,
    "bounds": [
      [
        -20.0,
        -30.0,
        -20.0
      ],
      [
        20.0,
        30.0,
        20.0
      ]
    ]
  },
  "step_volume": 95246.01776313846,
  "step_fixed_volume": 95246.01776313846,
  "step_integration_error": 2.685190571186426e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 95246.01776313846 / 95246.018 | PASS |
| diameter_mm = 6 mm · [picture](solidcraft/edit-01.png) | 94303.53996706154 / 94303.540 | PASS |
| length_mm = 48 mm · [picture](solidcraft/edit-02.png) | 93964.24796047386 / 93964.248 | PASS |
| pitch_mm = 10 mm · [picture](solidcraft/edit-03.png) | 93964.24796047382 / 93964.248 | PASS |
| pitch_mm = 8 mm · [picture](solidcraft/edit-04.png) | 93964.24796047386 / 93964.248 | PASS |
| length_mm = 40 mm · [picture](solidcraft/edit-05.png) | 94303.53996706154 / 94303.540 | PASS |
| diameter_mm = 4 mm · [picture](solidcraft/edit-06.png) | 95246.01776313846 / 95246.018 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 95246.01776313844,
    "bounds": [
      [
        -20,
        -30,
        -20
      ],
      [
        20,
        30,
        20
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
        "volume": 95246.01776313844,
        "bounds": [
          [
            -20.0,
            -30.0,
            -20.0
          ],
          [
            20.0,
            30.0,
            20.0
          ]
        ]
      }
    ],
    "volume": 95246.01776313844,
    "bounds": [
      [
        -20.0,
        -30.0,
        -20.0
      ],
      [
        20.0,
        30.0,
        20.0
      ]
    ]
  },
  "step_volume": 95246.01776313859,
  "step_fixed_volume": 95246.01776313857,
  "step_integration_error": 2.1316282072803e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 95246.01776313844 / 95246.018 | PASS |
| diameter_mm = 6 mm · [picture](mitcad/edit-01.png) | 94303.53996706152 / 94303.540 | PASS |
| length_mm = 48 mm · [picture](mitcad/edit-02.png) | 93964.24796047382 / 93964.248 | PASS |
| pitch_mm = 10 mm · [picture](mitcad/edit-03.png) | 93964.24796047382 / 93964.248 | PASS |
| pitch_mm = 8 mm · [picture](mitcad/edit-04.png) | 93964.24796047382 / 93964.248 | PASS |
| length_mm = 40 mm · [picture](mitcad/edit-05.png) | 94303.53996706152 / 94303.540 | PASS |
| diameter_mm = 4 mm · [picture](mitcad/edit-06.png) | 95246.01776313844 / 95246.018 | PASS |

All local probe coordinates and expected values are in result.json.
