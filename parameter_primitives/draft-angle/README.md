# draft-angle

Change the draft without moving the fixed bottom.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/issues/83

```python
from cbf import Box, Parameter, Type, this

tilt = Parameter(5, Type.ANGLE)
model = Box(60, 40, 20).draft(tilt, this.side, fixed=this.bottom)
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 44582.09896558227,
    "bounds": [
      [
        -30,
        -20,
        -10
      ],
      [
        30,
        20,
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
        "volume": 44582.09896558227,
        "bounds": [
          [
            -30.000000000000007,
            -20.000000000000007,
            -10.0
          ],
          [
            30.0,
            20.0,
            10.000000000000004
          ]
        ]
      }
    ],
    "volume": 44582.09896558227,
    "bounds": [
      [
        -30.000000000000007,
        -20.000000000000007,
        -10.0
      ],
      [
        30.0,
        20.0,
        10.000000000000004
      ]
    ]
  },
  "step_volume": 44582.09896558227,
  "step_fixed_volume": 44582.09896558227,
  "step_integration_error": 3.084812847011276e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 44582.09896558227 / 44582.099 | PASS |
| tilt = 12 deg · [picture](solidcraft/edit-01.png) | 39979.660646894925 / 39979.661 | PASS |
| tilt = 2 deg · [picture](solidcraft/edit-02.png) | 46616.17679517697 / 46616.177 | PASS |
| tilt = 5 deg · [picture](solidcraft/edit-03.png) | 44582.09896558227 / 44582.099 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 44582.09896558227,
    "bounds": [
      [
        -30,
        -20,
        -10
      ],
      [
        30,
        20,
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
        "volume": 44582.09896558226,
        "bounds": [
          [
            -30.0,
            -20.0,
            -10.0
          ],
          [
            30.000000000000004,
            20.0,
            10.000000000000002
          ]
        ]
      }
    ],
    "volume": 44582.09896558226,
    "bounds": [
      [
        -30.0,
        -20.0,
        -10.0
      ],
      [
        30.000000000000004,
        20.0,
        10.000000000000002
      ]
    ]
  },
  "step_volume": 44582.0989655822,
  "step_fixed_volume": 44582.09896558165,
  "step_integration_error": 2.79362476176879e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 44582.09896558226 / 44582.099 | PASS |
| tilt = 12 deg · [picture](mitcad/edit-01.png) | 39979.66064689492 / 39979.661 | PASS |
| tilt = 2 deg · [picture](mitcad/edit-02.png) | 46616.17679517699 / 46616.177 | PASS |
| tilt = 5 deg · [picture](mitcad/edit-03.png) | 44582.09896558226 / 44582.099 | PASS |

All local probe coordinates and expected values are in result.json.
