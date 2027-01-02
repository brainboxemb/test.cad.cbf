# through-pattern-count

Control: a native through-cut feature pattern should retain its count link.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/issues/60

```python
from cbf import Box, Circle, Linear, Parameter, Sketch, Type

count = Parameter(3, Type.COUNT)
plate = Box(100, 20, 10)
with Sketch(plate.top) as drill:
    Circle(d=6).at(x=-40)

model = plate - drill.extrude(through_all=True).pattern(Linear(count, x=15))
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 19151.769983530758,
    "bounds": [
      [
        -50,
        -10,
        -5
      ],
      [
        50,
        10,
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
        "volume": 19151.769983530754,
        "bounds": [
          [
            -50.0,
            -10.0,
            -5.0
          ],
          [
            50.0,
            10.0,
            5.000000000000002
          ]
        ]
      }
    ],
    "volume": 19151.769983530754,
    "bounds": [
      [
        -50.0,
        -10.0,
        -5.0
      ],
      [
        50.0,
        10.0,
        5.000000000000002
      ]
    ]
  },
  "step_volume": 19151.769983530758,
  "step_fixed_volume": 19151.769983530754,
  "step_integration_error": 2.8694995098004043e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 19151.769983530754 / 19151.770 | PASS |
| count = 2 · [picture](solidcraft/edit-01.png) | 19434.513322353836 / 19434.513 | PASS |
| count = 6 · [picture](solidcraft/edit-02.png) | 18303.539967061508 / 18303.540 | PASS |
| count = 3 · [picture](solidcraft/edit-03.png) | 19151.769983530754 / 19151.770 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 19151.769983530758,
    "bounds": [
      [
        -50,
        -10,
        -5
      ],
      [
        50,
        10,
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
        "volume": 19151.769983530754,
        "bounds": [
          [
            -50.0,
            -10.0,
            -5.0
          ],
          [
            50.0,
            10.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 19151.769983530754,
    "bounds": [
      [
        -50.0,
        -10.0,
        -5.0
      ],
      [
        50.0,
        10.0,
        5.0
      ]
    ]
  },
  "step_volume": 19151.769983530758,
  "step_fixed_volume": 19151.769983530594,
  "step_integration_error": 2.8694995098004043e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 19151.769983530754 / 19151.770 | PASS |
| count = 2 · [picture](mitcad/edit-01.png) | 19434.51332235384 / 19434.513 | PASS |
| count = 6 · [picture](mitcad/edit-02.png) | 18303.5399670615 / 18303.540 | PASS |
| count = 3 · [picture](mitcad/edit-03.png) | 19151.769983530754 / 19151.770 | PASS |

All local probe coordinates and expected values are in result.json.
