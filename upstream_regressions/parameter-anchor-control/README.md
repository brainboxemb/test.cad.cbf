# parameter-anchor-control

Change the same anchored box using ordinary native parameter edits.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/issues/97

```python
"""Same box with a directly edited native parameter rather than configurations."""
from cbf import Anchor, Box, Parameter

guide = Parameter(6)
model = Box(10, guide + 1 - 2.3, 5, anchor=Anchor.FRONT_BOTTOM).at(y=2.3)
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 235.0,
    "bounds": [
      [
        -5,
        2.3,
        0
      ],
      [
        5,
        7,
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
        "volume": 235.0,
        "bounds": [
          [
            -5.0,
            2.3,
            0.0
          ],
          [
            5.0,
            7.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 235.0,
    "bounds": [
      [
        -5.0,
        2.3,
        0.0
      ],
      [
        5.0,
        7.0,
        5.0
      ]
    ]
  },
  "step_volume": 235.00000000000006,
  "step_fixed_volume": 235.0,
  "step_integration_error": 2.2676895822130855e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 235.0 / 235.000 | PASS |
| guide = 4 mm · [picture](solidcraft/edit-01.png) | 135.00000000000003 / 135.000 | PASS |
| guide = 6 mm · [picture](solidcraft/edit-02.png) | 235.0 / 235.000 | PASS |
| guide = 4 mm · [picture](solidcraft/edit-03.png) | 135.00000000000003 / 135.000 | PASS |
| guide = 6 mm · [picture](solidcraft/edit-04.png) | 235.0 / 235.000 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 235.0,
    "bounds": [
      [
        -5,
        2.3,
        0
      ],
      [
        5,
        7,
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
        "volume": 234.99999999999997,
        "bounds": [
          [
            -5.0,
            2.3,
            0.0
          ],
          [
            5.0,
            7.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 234.99999999999997,
    "bounds": [
      [
        -5.0,
        2.3,
        0.0
      ],
      [
        5.0,
        7.0,
        5.0
      ]
    ]
  },
  "step_volume": 235.00000000000006,
  "step_fixed_volume": 235.0,
  "step_integration_error": 2.1316282072803e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 234.99999999999997 / 235.000 | PASS |
| guide = 4 mm · [picture](mitcad/edit-01.png) | 135.0 / 135.000 | PASS |
| guide = 6 mm · [picture](mitcad/edit-02.png) | 234.99999999999997 / 235.000 | PASS |
| guide = 4 mm · [picture](mitcad/edit-03.png) | 135.0 / 135.000 | PASS |
| guide = 6 mm · [picture](mitcad/edit-04.png) | 234.99999999999997 / 235.000 | PASS |

All local probe coordinates and expected values are in result.json.
