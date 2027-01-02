# cone-top-radius

top_radius must update geometry and return to its initial value.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/issues/83

```python
from cbf import Cone, Parameter

top_radius = Parameter(4)
model = Cone(r=12, top_r=top_radius, h=20)
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 4356.3418129778465,
    "bounds": [
      [
        -12,
        -12,
        -10
      ],
      [
        12,
        12,
        10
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
        "volume": 4356.341812977848,
        "bounds": [
          [
            -12.0,
            -12.0,
            -10.0
          ],
          [
            12.0,
            12.0,
            10.0
          ]
        ]
      }
    ],
    "volume": 4356.341812977848,
    "bounds": [
      [
        -12.0,
        -12.0,
        -10.0
      ],
      [
        12.0,
        12.0,
        10.0
      ]
    ]
  },
  "step_volume": 4356.341812977849,
  "step_fixed_volume": 4356.341812977847,
  "step_integration_error": 3.1579677144893323e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 4356.341812977848 / 4356.342 | PASS |
| top_radius = 7 mm · [picture](solidcraft/edit-01.png) | 5801.474433629152 / 5801.474 | PASS |
| top_radius = 2 mm · [picture](solidcraft/edit-02.png) | 3602.3595761162956 / 3602.360 | PASS |
| top_radius = 4 mm · [picture](solidcraft/edit-03.png) | 4356.341812977848 / 4356.342 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 4356.3418129778465,
    "bounds": [
      [
        -12,
        -12,
        -10
      ],
      [
        12,
        12,
        10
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
        "volume": 4356.3418129778465,
        "bounds": [
          [
            -12.0,
            -12.0,
            -10.0
          ],
          [
            12.0,
            12.0,
            10.0
          ]
        ]
      }
    ],
    "volume": 4356.3418129778465,
    "bounds": [
      [
        -12.0,
        -12.0,
        -10.0
      ],
      [
        12.0,
        12.0,
        10.0
      ]
    ]
  },
  "step_volume": 4356.341812980879,
  "step_fixed_volume": 4356.34181298088,
  "step_integration_error": 3.157967714489336e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 4356.3418129778465 / 4356.342 | PASS |
| top_radius = 7 mm · [picture](mitcad/edit-01.png) | 5801.4744336291515 / 5801.474 | PASS |
| top_radius = 2 mm · [picture](mitcad/edit-02.png) | 3602.359576116295 / 3602.360 | PASS |
| top_radius = 4 mm · [picture](mitcad/edit-03.png) | 4356.3418129778465 / 4356.342 | PASS |

All local probe coordinates and expected values are in result.json.
