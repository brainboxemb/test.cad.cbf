# blind-hole-size

Diameter and depth change independently in a blind hole.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/issues/83

```python
from cbf import Box, Parameter

diameter = Parameter(6)
depth = Parameter(4)
plate = Box(50, 30, 12)
model = plate.hole(plate.top, d=diameter, at=(10, 0), depth=depth)
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 17886.902664470766,
    "bounds": [
      [
        -25,
        -15,
        -6
      ],
      [
        25,
        15,
        6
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
        "volume": 17886.902664470766,
        "bounds": [
          [
            -25.0,
            -15.0,
            -6.0
          ],
          [
            25.0,
            15.0,
            6.000000000000001
          ]
        ]
      }
    ],
    "volume": 17886.902664470766,
    "bounds": [
      [
        -25.0,
        -15.0,
        -6.0
      ],
      [
        25.0,
        15.0,
        6.000000000000001
      ]
    ]
  },
  "step_volume": 17886.902664470766,
  "step_fixed_volume": 17886.902664470766,
  "step_integration_error": 3.769546289141947e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 17886.902664470766 / 17886.903 | PASS |
| diameter = 10 mm · [picture](solidcraft/edit-01.png) | 17685.840734641017 / 17685.841 | PASS |
| depth = 8 mm · [picture](solidcraft/edit-02.png) | 17371.68146928204 / 17371.681 | PASS |
| diameter = 6 mm · [picture](solidcraft/edit-03.png) | 17773.805328941537 / 17773.805 | PASS |
| depth = 4 mm · [picture](solidcraft/edit-04.png) | 17886.902664470766 / 17886.903 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 17886.902664470766,
    "bounds": [
      [
        -25,
        -15,
        -6
      ],
      [
        25,
        15,
        6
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
        "volume": 17886.902664470766,
        "bounds": [
          [
            -25.0,
            -15.0,
            -6.0
          ],
          [
            25.0,
            15.0,
            6.0
          ]
        ]
      }
    ],
    "volume": 17886.902664470766,
    "bounds": [
      [
        -25.0,
        -15.0,
        -6.0
      ],
      [
        25.0,
        15.0,
        6.0
      ]
    ]
  },
  "step_volume": 17886.902664470766,
  "step_fixed_volume": 17886.902664470763,
  "step_integration_error": 1.8847731445709725e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 17886.902664470766 / 17886.903 | PASS |
| diameter = 10 mm · [picture](mitcad/edit-01.png) | 17685.840734641017 / 17685.841 | PASS |
| depth = 8 mm · [picture](mitcad/edit-02.png) | 17371.681469282044 / 17371.681 | PASS |
| diameter = 6 mm · [picture](mitcad/edit-03.png) | 17773.805328941533 / 17773.805 | PASS |
| depth = 4 mm · [picture](mitcad/edit-04.png) | 17886.902664470766 / 17886.903 | PASS |

All local probe coordinates and expected values are in result.json.
