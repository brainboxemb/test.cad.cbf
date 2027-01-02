# outline-concave-radius

Vary an internal corner radius without moving the straight edges.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/issues/57

```python
from cbf import Outline, Parameter, Plane, Sketch

r = Parameter(3)
with Sketch(Plane.XY) as drawing:
    Outline(0, 0).right(30).up(10).left(20, radius=r).up(20).left(10).close()

model = drawing.extrude(5)
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 2509.6570826471147,
    "bounds": [
      [
        0,
        0,
        0
      ],
      [
        30,
        30,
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
        "volume": 2509.657082647115,
        "bounds": [
          [
            0.0,
            0.0,
            0.0
          ],
          [
            30.0,
            30.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 2509.657082647115,
    "bounds": [
      [
        0.0,
        0.0,
        0.0
      ],
      [
        30.0,
        30.0,
        5.0
      ]
    ]
  },
  "step_volume": 2509.657082647115,
  "step_fixed_volume": 2509.6570826471147,
  "step_integration_error": 2.1392684517508394e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 2509.657082647115 / 2509.657 | PASS |
| r = 1 mm · [picture](solidcraft/edit-01.png) | 2501.073009183013 / 2501.073 | PASS |
| r = 7 mm · [picture](solidcraft/edit-02.png) | 2552.5774499676254 / 2552.577 | PASS |
| r = 3 mm · [picture](solidcraft/edit-03.png) | 2509.657082647115 / 2509.657 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 2509.6570826471147,
    "bounds": [
      [
        0,
        0,
        0
      ],
      [
        30,
        30,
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
        "volume": 2509.6570826471147,
        "bounds": [
          [
            0.0,
            0.0,
            0.0
          ],
          [
            30.0,
            30.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 2509.6570826471147,
    "bounds": [
      [
        0.0,
        0.0,
        0.0
      ],
      [
        30.0,
        30.0,
        5.0
      ]
    ]
  },
  "step_volume": 2509.657082647113,
  "step_fixed_volume": 2509.657082647113,
  "step_integration_error": 2.1392684517508394e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 2509.6570826471147 / 2509.657 | PASS |
| r = 1 mm · [picture](mitcad/edit-01.png) | 2501.0730091830123 / 2501.073 | PASS |
| r = 7 mm · [picture](mitcad/edit-02.png) | 2552.5774499676245 / 2552.577 | PASS |
| r = 3 mm · [picture](mitcad/edit-03.png) | 2509.6570826471147 / 2509.657 | PASS |

All local probe coordinates and expected values are in result.json.
