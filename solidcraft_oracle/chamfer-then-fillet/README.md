# chamfer-then-fillet

Upstream SolidCraft regression with independent material targets.

Source: https://github.com/tangency-labs/solidcraft/tree/90264cb2467e117663a5d322ad27c3f5b7319b68/tests/oracle/34-chamfer-then-fillet

```python
"""Upstream SolidCraft regression: chamfer then fillet."""
from cbf import Anchor, Axis, Box, Edges, Parameter

round_radius_mm = Parameter(2)
stock = Box(40,30,20,anchor=Anchor.BOTTOM).at(x=20,y=15)
beveled = stock.chamfer(5,Edges.along(Axis.Z,of=stock))
model = beveled.fillet(round_radius_mm,Edges.around(stock.top))
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 22892.421330012567,
    "bounds": [
      [
        0,
        0,
        0
      ],
      [
        40,
        30,
        20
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
        "volume": 22892.42133001257,
        "bounds": [
          [
            0.0,
            0.0,
            0.0
          ],
          [
            40.0,
            30.000000000000004,
            20.0
          ]
        ]
      }
    ],
    "volume": 22892.42133001257,
    "bounds": [
      [
        0.0,
        0.0,
        0.0
      ],
      [
        40.0,
        30.000000000000004,
        20.0
      ]
    ]
  },
  "step_volume": 22892.421321424583,
  "step_fixed_volume": 22892.421317106375,
  "step_integration_error": 3.723142116024044e-14,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 22892.42133001257 / 22892.421 | PASS |
| round_radius_mm = 1 mm · [picture](solidcraft/edit-01.png) | 22972.787646143108 / 22972.788 | PASS |
| round_radius_mm = 2 mm · [picture](solidcraft/edit-02.png) | 22892.42133001257 / 22892.421 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 22892.421330012567,
    "bounds": [
      [
        0,
        0,
        0
      ],
      [
        40,
        30,
        20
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
        "volume": 22892.421329887737,
        "bounds": [
          [
            -8.881784197001252e-16,
            -1.3322676295501878e-15,
            0.0
          ],
          [
            40.0,
            30.0,
            20.0
          ]
        ]
      }
    ],
    "volume": 22892.421329887737,
    "bounds": [
      [
        -8.881784197001252e-16,
        -1.3322676295501878e-15,
        0.0
      ],
      [
        40.0,
        30.0,
        20.0
      ]
    ]
  },
  "step_volume": 22892.42132988789,
  "step_fixed_volume": 22892.4213298879,
  "step_integration_error": 3.349530578525385e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 22892.421329887737 / 22892.421 | PASS |
| round_radius_mm = 1 mm · [picture](mitcad/edit-01.png) | 22972.787646112913 / 22972.788 | PASS |
| round_radius_mm = 2 mm · [picture](mitcad/edit-02.png) | 22892.421329887737 / 22892.421 | PASS |

All local probe coordinates and expected values are in result.json.
