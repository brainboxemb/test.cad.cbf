# symmetric-join

Apply three linked sketch circles in one symmetric join

Source: https://github.com/brainboxemb/lib.py.cad.cbpf/issues/1203

```python
"""Apply one linked circle pattern as a symmetric join."""

from cbf import Box, Circle, Linear, Parameter, Plane, Sketch

diameter_mm = Parameter(4)
length_mm = Parameter(40)
pitch_mm = Parameter(8)

with Sketch(Plane.XZ) as ribs:
    Circle(d=diameter_mm).at(x=-20).pattern(
        Linear(3, y=pitch_mm, centered=True)
    )

stock = Box(40, 60, 40)
model = stock + ribs.extrude(length_mm, centered=True)
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 96753.98223686156,
    "bounds": [
      [
        -22.0,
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
        "volume": 96753.98223686154,
        "bounds": [
          [
            -22.0,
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
    "volume": 96753.98223686154,
    "bounds": [
      [
        -22.0,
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
  "step_volume": 96753.98223686156,
  "step_fixed_volume": 96753.98223686156,
  "step_integration_error": 4.783041961674781e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 96753.98223686154 / 96753.982 | PASS |
| diameter_mm = 6 mm · [picture](solidcraft/edit-01.png) | 97696.46003293844 / 97696.460 | PASS |
| length_mm = 48 mm · [picture](solidcraft/edit-02.png) | 98035.75203952615 / 98035.752 | PASS |
| pitch_mm = 10 mm · [picture](solidcraft/edit-03.png) | 98035.75203952618 / 98035.752 | PASS |
| pitch_mm = 8 mm · [picture](solidcraft/edit-04.png) | 98035.75203952615 / 98035.752 | PASS |
| length_mm = 40 mm · [picture](solidcraft/edit-05.png) | 97696.46003293844 / 97696.460 | PASS |
| diameter_mm = 4 mm · [picture](solidcraft/edit-06.png) | 96753.98223686154 / 96753.982 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 96753.98223686156,
    "bounds": [
      [
        -22.0,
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
        "volume": 96753.98223686156,
        "bounds": [
          [
            -22.0,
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
    "volume": 96753.98223686156,
    "bounds": [
      [
        -22.0,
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
  "step_volume": 96753.98223686163,
  "step_fixed_volume": 96753.9822368616,
  "step_integration_error": 7.174562942512033e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 96753.98223686156 / 96753.982 | PASS |
| diameter_mm = 6 mm · [picture](mitcad/edit-01.png) | 97696.46003293851 / 97696.460 | PASS |
| length_mm = 48 mm · [picture](mitcad/edit-02.png) | 98035.75203952623 / 98035.752 | PASS |
| pitch_mm = 10 mm · [picture](mitcad/edit-03.png) | 98035.75203952623 / 98035.752 | PASS |
| pitch_mm = 8 mm · [picture](mitcad/edit-04.png) | 98035.75203952623 / 98035.752 | PASS |
| length_mm = 40 mm · [picture](mitcad/edit-05.png) | 97696.46003293851 / 97696.460 | PASS |
| diameter_mm = 4 mm · [picture](mitcad/edit-06.png) | 96753.98223686156 / 96753.982 | PASS |

All local probe coordinates and expected values are in result.json.
