# cylinder-radius-position

Radius and center of a primitive must retain their links.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/issues/83

```python
from cbf import Cylinder, Parameter

radius = Parameter(6)
place = Parameter(12)
model = Cylinder(r=radius, h=10).move(x=place)
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 1130.9733552923256,
    "bounds": [
      [
        6,
        -6,
        -5
      ],
      [
        18,
        6,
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
        "volume": 1130.9733552923262,
        "bounds": [
          [
            5.999999999999997,
            -6.000000000000003,
            -5.0
          ],
          [
            18.000000000000004,
            6.000000000000002,
            5.0
          ]
        ]
      }
    ],
    "volume": 1130.9733552923262,
    "bounds": [
      [
        5.999999999999997,
        -6.000000000000003,
        -5.0
      ],
      [
        18.000000000000004,
        6.000000000000002,
        5.0
      ]
    ]
  },
  "step_volume": 1130.973355292326,
  "step_fixed_volume": 1130.9733552923256,
  "step_integration_error": 1.5789838572446657e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 1130.9733552923262 / 1130.973 | PASS |
| radius = 9 mm · [picture](solidcraft/edit-01.png) | 2544.6900494077345 / 2544.690 | PASS |
| place = 20 mm · [picture](solidcraft/edit-02.png) | 2544.6900494077345 / 2544.690 | PASS |
| radius = 6 mm · [picture](solidcraft/edit-03.png) | 1130.9733552923262 / 1130.973 | PASS |
| place = 12 mm · [picture](solidcraft/edit-04.png) | 1130.9733552923262 / 1130.973 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 1130.9733552923256,
    "bounds": [
      [
        6,
        -6,
        -5
      ],
      [
        18,
        6,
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
        "volume": 1130.9733552923256,
        "bounds": [
          [
            6.0,
            -6.0,
            -5.0
          ],
          [
            18.0,
            6.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 1130.9733552923256,
    "bounds": [
      [
        6.0,
        -6.0,
        -5.0
      ],
      [
        18.0,
        6.0,
        5.0
      ]
    ]
  },
  "step_volume": 1130.9733552923258,
  "step_fixed_volume": 1130.9733552923258,
  "step_integration_error": 3.157967714489336e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 1130.9733552923256 / 1130.973 | PASS |
| radius = 9 mm · [picture](mitcad/edit-01.png) | 2544.6900494077317 / 2544.690 | PASS |
| place = 20 mm · [picture](mitcad/edit-02.png) | 2544.6900494077317 / 2544.690 | PASS |
| radius = 6 mm · [picture](mitcad/edit-03.png) | 1130.9733552923256 / 1130.973 | PASS |
| place = 12 mm · [picture](mitcad/edit-04.png) | 1130.9733552923256 / 1130.973 | PASS |

All local probe coordinates and expected values are in result.json.
