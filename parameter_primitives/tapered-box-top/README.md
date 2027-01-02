# tapered-box-top

top_width must update geometry and return to its initial value.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/issues/83

```python
from cbf import Parameter, TaperedBox

top_width = Parameter(20)
model = TaperedBox(50, 40, 20, top_length=30, top_width=top_width)
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 24666.666666666664,
    "bounds": [
      [
        -25,
        -20,
        -10
      ],
      [
        25,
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
        "volume": 24666.66666666666,
        "bounds": [
          [
            -25.0,
            -20.0,
            -10.000000000000005
          ],
          [
            25.0,
            20.0,
            10.000000000000002
          ]
        ]
      }
    ],
    "volume": 24666.66666666666,
    "bounds": [
      [
        -25.0,
        -20.0,
        -10.000000000000005
      ],
      [
        25.0,
        20.0,
        10.000000000000002
      ]
    ]
  },
  "step_volume": 24666.66666666667,
  "step_fixed_volume": 24666.66666666667,
  "step_integration_error": 1.7404671430534638e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 24666.66666666666 / 24666.667 | PASS |
| top_width = 32 mm · [picture](solidcraft/edit-01.png) | 29066.666666666668 / 29066.667 | PASS |
| top_width = 12 mm · [picture](solidcraft/edit-02.png) | 21733.33333333333 / 21733.333 | PASS |
| top_width = 20 mm · [picture](solidcraft/edit-03.png) | 24666.66666666666 / 24666.667 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 24666.666666666664,
    "bounds": [
      [
        -25,
        -20,
        -10
      ],
      [
        25,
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
        "volume": 24666.666666666668,
        "bounds": [
          [
            -25.0000001,
            -20.0000001,
            -10.0000001
          ],
          [
            25.0000001,
            20.0000001,
            10.0000001
          ]
        ]
      }
    ],
    "volume": 24666.666666666668,
    "bounds": [
      [
        -25.0000001,
        -20.0000001,
        -10.0000001
      ],
      [
        25.0000001,
        20.0000001,
        10.0000001
      ]
    ]
  },
  "step_volume": 24666.666666666668,
  "step_fixed_volume": 24666.66666666667,
  "step_integration_error": 5.329070518200751e-17,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 24666.666666666668 / 24666.667 | PASS |
| top_width = 32 mm · [picture](mitcad/edit-01.png) | 29066.666666666668 / 29066.667 | PASS |
| top_width = 12 mm · [picture](mitcad/edit-02.png) | 21733.333333333336 / 21733.333 | PASS |
| top_width = 20 mm · [picture](mitcad/edit-03.png) | 24666.666666666668 / 24666.667 | PASS |

All local probe coordinates and expected values are in result.json.
