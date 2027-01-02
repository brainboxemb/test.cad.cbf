# coaxial-extrudes

Upstream SolidCraft regression with independent material targets.

Source: https://github.com/tangency-labs/solidcraft/tree/90264cb2467e117663a5d322ad27c3f5b7319b68/tests/oracle/38-coincident-cylinders

```python
"""Upstream SolidCraft regression: coaxial extrudes."""
from cbf import Circle, Parameter, Plane, Sketch

offset_mm = Parameter(20)
with Sketch(Plane.XY) as first:
    Circle(d=20)
with Sketch(Plane.XY.offset(offset_mm)) as second:
    Circle(d=20)
model = first.extrude(30) + second.extrude(30)
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 15707.963267948966,
    "bounds": [
      [
        -10,
        -10,
        0
      ],
      [
        10,
        10,
        50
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
        "volume": 15707.963267948966,
        "bounds": [
          [
            -10.0,
            -10.0,
            0.0
          ],
          [
            10.0,
            10.0,
            50.0
          ]
        ]
      }
    ],
    "volume": 15707.963267948966,
    "bounds": [
      [
        -10.0,
        -10.0,
        0.0
      ],
      [
        10.0,
        10.0,
        50.0
      ]
    ]
  },
  "step_volume": 15707.963267948966,
  "step_fixed_volume": 15707.963267948966,
  "step_integration_error": 1.8189894035458568e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 15707.963267948966 / 15707.963 | PASS |
| offset_mm = 15 mm · [picture](solidcraft/edit-01.png) | 14137.166941154072 / 14137.167 | PASS |
| offset_mm = 20 mm · [picture](solidcraft/edit-02.png) | 15707.963267948966 / 15707.963 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 15707.963267948966,
    "bounds": [
      [
        -10,
        -10,
        0
      ],
      [
        10,
        10,
        50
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
        "volume": 15707.963267948964,
        "bounds": [
          [
            -10.0,
            -10.0,
            0.0
          ],
          [
            10.0,
            10.0,
            50.0
          ]
        ]
      }
    ],
    "volume": 15707.963267948964,
    "bounds": [
      [
        -10.0,
        -10.0,
        0.0
      ],
      [
        10.0,
        10.0,
        50.0
      ]
    ]
  },
  "step_volume": 15707.963267948959,
  "step_fixed_volume": 15707.963267948966,
  "step_integration_error": 2.714073328182202e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 15707.963267948964 / 15707.963 | PASS |
| offset_mm = 15 mm · [picture](mitcad/edit-01.png) | 14137.166941154073 / 14137.167 | PASS |
| offset_mm = 20 mm · [picture](mitcad/edit-02.png) | 15707.963267948964 / 15707.963 | PASS |

All local probe coordinates and expected values are in result.json.
