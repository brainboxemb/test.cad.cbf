# extrude-height

height must update geometry and return to its initial value.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/issues/83

```python
from cbf import Parameter, Plane, Rectangle, Sketch

height = Parameter(8)
with Sketch(Plane.XY.offset(3)) as profile:
    Rectangle(30, 20)

model = profile.extrude(height)
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 4800,
    "bounds": [
      [
        -15,
        -10,
        3
      ],
      [
        15,
        10,
        11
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
        "volume": 4800.0,
        "bounds": [
          [
            -15.0,
            -10.0,
            3.0
          ],
          [
            15.0,
            10.0,
            11.0
          ]
        ]
      }
    ],
    "volume": 4800.0,
    "bounds": [
      [
        -15.0,
        -10.0,
        3.0
      ],
      [
        15.0,
        10.0,
        11.0
      ]
    ]
  },
  "step_volume": 4800.0,
  "step_fixed_volume": 4800.0,
  "step_integration_error": 1.7763568394002503e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 4800.0 / 4800.000 | PASS |
| height = 15 mm · [picture](solidcraft/edit-01.png) | 9000.0 / 9000.000 | PASS |
| height = 4 mm · [picture](solidcraft/edit-02.png) | 2400.0 / 2400.000 | PASS |
| height = 8 mm · [picture](solidcraft/edit-03.png) | 4800.0 / 4800.000 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 4800,
    "bounds": [
      [
        -15,
        -10,
        3
      ],
      [
        15,
        10,
        11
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
        "volume": 4800.0,
        "bounds": [
          [
            -15.0,
            -10.0,
            3.0
          ],
          [
            15.0,
            10.0,
            11.0
          ]
        ]
      }
    ],
    "volume": 4800.0,
    "bounds": [
      [
        -15.0,
        -10.0,
        3.0
      ],
      [
        15.0,
        10.0,
        11.0
      ]
    ]
  },
  "step_volume": 4800.0,
  "step_fixed_volume": 4800.0,
  "step_integration_error": 1.7763568394002503e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 4800.0 / 4800.000 | PASS |
| height = 15 mm · [picture](mitcad/edit-01.png) | 9000.0 / 9000.000 | PASS |
| height = 4 mm · [picture](mitcad/edit-02.png) | 2400.0 / 2400.000 | PASS |
| height = 8 mm · [picture](mitcad/edit-03.png) | 4800.0 / 4800.000 | PASS |

All local probe coordinates and expected values are in result.json.
