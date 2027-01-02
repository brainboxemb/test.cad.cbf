# mirror-plane-offset

offset must update geometry and return to its initial value.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/issues/83

```python
from cbf import Box, Parameter, Plane

offset = Parameter(15)
seed = Box(10, 8, 6).move(x=5)
model = seed.mirror(Plane.YZ.offset(offset))
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 480,
    "bounds": [
      [
        20,
        -4,
        -3
      ],
      [
        30,
        4,
        3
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
        "volume": 480.0,
        "bounds": [
          [
            20.0,
            -4.0,
            -3.0
          ],
          [
            30.0,
            4.0,
            3.0
          ]
        ]
      }
    ],
    "volume": 480.0,
    "bounds": [
      [
        20.0,
        -4.0,
        -3.0
      ],
      [
        30.0,
        4.0,
        3.0
      ]
    ]
  },
  "step_volume": 480.0,
  "step_fixed_volume": 480.0,
  "step_integration_error": 1.1102230246251568e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 480.0 / 480.000 | PASS |
| offset = 25 mm · [picture](solidcraft/edit-01.png) | 480.0 / 480.000 | PASS |
| offset = 0 mm · [picture](solidcraft/edit-02.png) | 480.0 / 480.000 | PASS |
| offset = 15 mm · [picture](solidcraft/edit-03.png) | 480.0 / 480.000 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 480,
    "bounds": [
      [
        20,
        -4,
        -3
      ],
      [
        30,
        4,
        3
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
        "volume": 479.99999999999994,
        "bounds": [
          [
            20.0,
            -4.0,
            -3.0
          ],
          [
            30.0,
            4.0,
            3.0
          ]
        ]
      }
    ],
    "volume": 479.99999999999994,
    "bounds": [
      [
        20.0,
        -4.0,
        -3.0
      ],
      [
        30.0,
        4.0,
        3.0
      ]
    ]
  },
  "step_volume": 480.0,
  "step_fixed_volume": 480.0,
  "step_integration_error": 1.1102230246251568e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 479.99999999999994 / 480.000 | PASS |
| offset = 25 mm · [picture](mitcad/edit-01.png) | 479.99999999999994 / 480.000 | PASS |
| offset = 0 mm · [picture](mitcad/edit-02.png) | 479.99999999999994 / 480.000 | PASS |
| offset = 15 mm · [picture](mitcad/edit-03.png) | 479.99999999999994 / 480.000 | PASS |

All local probe coordinates and expected values are in result.json.
