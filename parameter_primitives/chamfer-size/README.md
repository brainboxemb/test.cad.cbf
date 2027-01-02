# chamfer-size

bevel must update geometry and return to its initial value.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/issues/83

```python
from cbf import Axis, Box, Edges, Parameter

bevel = Parameter(3)
plate = Box(40, 30, 10)
model = plate.chamfer(bevel, Edges.along(Axis.Z))
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 11820,
    "bounds": [
      [
        -20,
        -15,
        -5
      ],
      [
        20,
        15,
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
        "volume": 11820.000000000002,
        "bounds": [
          [
            -20.0,
            -15.0,
            -5.0
          ],
          [
            20.0,
            15.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 11820.000000000002,
    "bounds": [
      [
        -20.0,
        -15.0,
        -5.0
      ],
      [
        20.0,
        15.0,
        5.0
      ]
    ]
  },
  "step_volume": 11820.0,
  "step_fixed_volume": 11820.0,
  "step_integration_error": 1.7312716404307007e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 11820.000000000002 / 11820.000 | PASS |
| bevel = 6 mm · [picture](solidcraft/edit-01.png) | 11280.000000000002 / 11280.000 | PASS |
| bevel = 1 mm · [picture](solidcraft/edit-02.png) | 11980.0 / 11980.000 | PASS |
| bevel = 3 mm · [picture](solidcraft/edit-03.png) | 11820.000000000002 / 11820.000 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 11820,
    "bounds": [
      [
        -20,
        -15,
        -5
      ],
      [
        20,
        15,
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
        "volume": 11820.0,
        "bounds": [
          [
            -20.0,
            -15.0,
            -5.0
          ],
          [
            20.0,
            15.000000000000002,
            5.0
          ]
        ]
      }
    ],
    "volume": 11820.0,
    "bounds": [
      [
        -20.0,
        -15.0,
        -5.0
      ],
      [
        20.0,
        15.000000000000002,
        5.0
      ]
    ]
  },
  "step_volume": 11820.000000000002,
  "step_fixed_volume": 11820.0,
  "step_integration_error": 2.1316282072803e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 11820.0 / 11820.000 | PASS |
| bevel = 6 mm · [picture](mitcad/edit-01.png) | 11280.0 / 11280.000 | PASS |
| bevel = 1 mm · [picture](mitcad/edit-02.png) | 11980.000000000004 / 11980.000 | PASS |
| bevel = 3 mm · [picture](mitcad/edit-03.png) | 11820.0 / 11820.000 | PASS |

All local probe coordinates and expected values are in result.json.
