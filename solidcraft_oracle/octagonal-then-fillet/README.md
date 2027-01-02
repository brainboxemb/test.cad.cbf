# octagonal-then-fillet

Upstream SolidCraft regression with independent material targets.

Source: https://github.com/tangency-labs/solidcraft/tree/90264cb2467e117663a5d322ad27c3f5b7319b68/tests/oracle/34-chamfer-then-fillet

```python
"""Upstream SolidCraft regression: octagonal then fillet."""
from cbf import Edges, Outline, Parameter, Plane, Sketch

round_radius_mm = Parameter(2)
with Sketch(Plane.XY) as octagon:
    (Outline(5,0).line_to(35,0).line_to(40,5)
     .line_to(40,25).line_to(35,30).line_to(5,30)
     .line_to(0,25).line_to(0,5).close())
stock = octagon.extrude(20)
model = stock.fillet(round_radius_mm,Edges.around(stock.top))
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
            -8.881784197001252e-16,
            0.0,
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
    "volume": 22892.42133001257,
    "bounds": [
      [
        -8.881784197001252e-16,
        0.0,
        0.0
      ],
      [
        40.0,
        30.0,
        20.0
      ]
    ]
  },
  "step_volume": 22892.42132142459,
  "step_fixed_volume": 22892.42129446492,
  "step_integration_error": 3.722871941348535e-14,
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
            -4.440892098500626e-16,
            -4.440892098500626e-16,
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
        -4.440892098500626e-16,
        -4.440892098500626e-16,
        0.0
      ],
      [
        40.0,
        30.0,
        20.0
      ]
    ]
  },
  "step_volume": 22892.42132988782,
  "step_fixed_volume": 22892.421329887817,
  "step_integration_error": 2.1316282072802997e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 22892.421329887737 / 22892.421 | PASS |
| round_radius_mm = 1 mm · [picture](mitcad/edit-01.png) | 22972.787646112905 / 22972.788 | PASS |
| round_radius_mm = 2 mm · [picture](mitcad/edit-02.png) | 22892.421329887737 / 22892.421 | PASS |

All local probe coordinates and expected values are in result.json.
