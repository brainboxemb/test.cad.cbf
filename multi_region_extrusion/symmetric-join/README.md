# symmetric-join

Extrude all three disconnected circles once: join

Source: https://github.com/brainboxemb/lib.py.cad.cbpf/issues/440

```python
"""Join the entire sketch of three half-embedded ribs."""

from cbf import Box, Circle, Parameter, Plane, Sketch

diameter_mm = Parameter(4)
length_mm = Parameter(40)

with Sketch(Plane.XZ) as ribs:
    Circle(d=diameter_mm).at(x=-20, y=-8)
    Circle(d=diameter_mm).at(x=-20, y=0)
    Circle(d=diameter_mm).at(x=-20, y=8)

body = Box(40, 60, 30)
model = body + ribs.extrude(length_mm, centered=True)
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 72753.98223686156,
    "bounds": [
      [
        -22.0,
        -30,
        -15
      ],
      [
        20,
        30,
        15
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
        "volume": 72753.98223686154,
        "bounds": [
          [
            -22.0,
            -30.0,
            -15.0
          ],
          [
            20.0,
            30.0,
            15.0
          ]
        ]
      }
    ],
    "volume": 72753.98223686154,
    "bounds": [
      [
        -22.0,
        -30.0,
        -15.0
      ],
      [
        20.0,
        30.0,
        15.0
      ]
    ]
  },
  "step_volume": 72753.98223686156,
  "step_fixed_volume": 72753.98223686156,
  "step_integration_error": 4.783041961674781e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 72753.98223686154 / 72753.982 | PASS |
| diameter_mm = 6 mm · [picture](solidcraft/edit-01.png) | 73696.46003293847 / 73696.460 | PASS |
| length_mm = 48 mm · [picture](solidcraft/edit-02.png) | 74035.75203952618 / 74035.752 | PASS |
| diameter_mm = 4 mm · [picture](solidcraft/edit-03.png) | 72904.77868423387 / 72904.779 | PASS |
| length_mm = 40 mm · [picture](solidcraft/edit-04.png) | 72753.98223686154 / 72753.982 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 72753.98223686156,
    "bounds": [
      [
        -22.0,
        -30,
        -15
      ],
      [
        20,
        30,
        15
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
        "volume": 72753.98223686156,
        "bounds": [
          [
            -22.0,
            -30.0,
            -15.0
          ],
          [
            20.0,
            30.0,
            15.0
          ]
        ]
      }
    ],
    "volume": 72753.98223686156,
    "bounds": [
      [
        -22.0,
        -30.0,
        -15.0
      ],
      [
        20.0,
        30.0,
        15.0
      ]
    ]
  },
  "step_volume": 72753.98223686159,
  "step_fixed_volume": 72753.98223686157,
  "step_integration_error": 7.174562942512033e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 72753.98223686156 / 72753.982 | PASS |
| diameter_mm = 6 mm · [picture](mitcad/edit-01.png) | 73696.4600329385 / 73696.460 | PASS |
| length_mm = 48 mm · [picture](mitcad/edit-02.png) | 74035.75203952617 / 74035.752 | PASS |
| diameter_mm = 4 mm · [picture](mitcad/edit-03.png) | 72904.77868423385 / 72904.779 | PASS |
| length_mm = 40 mm · [picture](mitcad/edit-04.png) | 72753.98223686156 / 72753.982 | PASS |

All local probe coordinates and expected values are in result.json.
