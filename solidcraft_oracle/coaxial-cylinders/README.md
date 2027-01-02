# coaxial-cylinders

Upstream SolidCraft regression with independent material targets.

Source: https://github.com/tangency-labs/solidcraft/tree/90264cb2467e117663a5d322ad27c3f5b7319b68/tests/oracle/38-coincident-cylinders

```python
"""Upstream SolidCraft regression: coaxial cylinders."""
from cbf import Anchor, Cylinder, Parameter

offset_mm = Parameter(20)
a = Cylinder(d=20,h=30,anchor=Anchor.BOTTOM)
b = Cylinder(d=20,h=30,anchor=Anchor.BOTTOM).move(z=offset_mm)
model = a+b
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
        "volume": 15707.96326794896,
        "bounds": [
          [
            -10.0,
            -10.000000000000002,
            0.0
          ],
          [
            10.000000000000004,
            10.000000000000002,
            50.00000000000001
          ]
        ]
      }
    ],
    "volume": 15707.96326794896,
    "bounds": [
      [
        -10.0,
        -10.000000000000002,
        0.0
      ],
      [
        10.000000000000004,
        10.000000000000002,
        50.00000000000001
      ]
    ]
  },
  "step_volume": 15707.963267948962,
  "step_fixed_volume": 15707.963267948964,
  "step_integration_error": 3.6379788070917116e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 15707.96326794896 / 15707.963 | PASS |
| offset_mm = 15 mm · [picture](solidcraft/edit-01.png) | 14137.166941154064 / 14137.167 | PASS |
| offset_mm = 20 mm · [picture](solidcraft/edit-02.png) | 15707.96326794896 / 15707.963 | PASS |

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
  "step_volume": 15707.963267948962,
  "step_fixed_volume": 15707.963267948966,
  "step_integration_error": 1.8189894035458578e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 15707.963267948964 / 15707.963 | PASS |
| offset_mm = 15 mm · [picture](mitcad/edit-01.png) | 14137.16694115407 / 14137.167 | PASS |
| offset_mm = 20 mm · [picture](mitcad/edit-02.png) | 15707.963267948964 / 15707.963 | PASS |

All local probe coordinates and expected values are in result.json.
