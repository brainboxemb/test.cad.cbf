# symmetric-cut

Extrude all three disconnected circles once: cut

Source: https://github.com/brainboxemb/lib.py.cad.cbpf/issues/440

```python
"""Cut the entire sketch of three half-embedded grooves."""

from cbf import Box, Circle, Parameter, Plane, Sketch

diameter_mm = Parameter(4)
length_mm = Parameter(40)

with Sketch(Plane.XZ) as ribs:
    Circle(d=diameter_mm).at(x=-20, y=-8)
    Circle(d=diameter_mm).at(x=-20, y=0)
    Circle(d=diameter_mm).at(x=-20, y=8)

body = Box(40, 60, 30)
model = body - ribs.extrude(length_mm, centered=True)
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 71246.01776313844,
    "bounds": [
      [
        -20,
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
        "volume": 71246.01776313846,
        "bounds": [
          [
            -20.0,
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
    "volume": 71246.01776313846,
    "bounds": [
      [
        -20.0,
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
  "step_volume": 71246.01776313846,
  "step_fixed_volume": 71246.01776313846,
  "step_integration_error": 2.9292988049306467e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 71246.01776313846 / 71246.018 | PASS |
| diameter_mm = 6 mm · [picture](solidcraft/edit-01.png) | 70303.53996706149 / 70303.540 | PASS |
| length_mm = 48 mm · [picture](solidcraft/edit-02.png) | 69964.24796047382 / 69964.248 | PASS |
| diameter_mm = 4 mm · [picture](solidcraft/edit-03.png) | 71095.22131576613 / 71095.221 | PASS |
| length_mm = 40 mm · [picture](solidcraft/edit-04.png) | 71246.01776313846 / 71246.018 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 71246.01776313844,
    "bounds": [
      [
        -20,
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
        "volume": 71246.01776313846,
        "bounds": [
          [
            -20.0,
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
    "volume": 71246.01776313846,
    "bounds": [
      [
        -20.0,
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
  "step_volume": 71246.01776313859,
  "step_fixed_volume": 71246.01776313857,
  "step_integration_error": 2.4223047810003414e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 71246.01776313846 / 71246.018 | PASS |
| diameter_mm = 6 mm · [picture](mitcad/edit-01.png) | 70303.53996706152 / 70303.540 | PASS |
| length_mm = 48 mm · [picture](mitcad/edit-02.png) | 69964.24796047382 / 69964.248 | PASS |
| diameter_mm = 4 mm · [picture](mitcad/edit-03.png) | 71095.22131576615 / 71095.221 | PASS |
| length_mm = 40 mm · [picture](mitcad/edit-04.png) | 71246.01776313846 / 71246.018 | PASS |

All local probe coordinates and expected values are in result.json.
