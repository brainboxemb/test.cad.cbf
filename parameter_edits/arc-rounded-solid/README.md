# arc-rounded-solid

Round a line-to-arc corner; compare sketch and solid fillet strategies.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/issues/59

```python
from cbf import Edges, Outline, Parameter, Plane, Sketch

size = Parameter(40)
with Sketch(Plane.XY) as drawing:
    (
        Outline(0, 0)
        .line_to(size, 0)
        .arc_to(size, 20, through=(size + 4, 10), name="arc")
        .line_to(0, 20, name="back")
        .close()
    )

part = drawing.extrude(5)
model = part.fillet(3, Edges.between(part.face("arc"), part.face("back")))
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 4273.637749400913,
    "bounds": [
      [
        0,
        0,
        0
      ],
      [
        44,
        20,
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
        "volume": 4273.637749400914,
        "bounds": [
          [
            0.0,
            0.0,
            0.0
          ],
          [
            44.0,
            20.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 4273.637749400914,
    "bounds": [
      [
        0.0,
        0.0,
        0.0
      ],
      [
        44.0,
        20.0,
        5.0
      ]
    ]
  },
  "step_volume": 4273.637749400915,
  "step_fixed_volume": 4273.637749400914,
  "step_integration_error": 2.1089101359224071e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 4273.637749400914 / 4273.638 | PASS |
| size = 25 mm · [picture](solidcraft/edit-01.png) | 2773.637749400914 / 2773.638 | PASS |
| size = 55 mm · [picture](solidcraft/edit-02.png) | 5773.637749400914 / 5773.638 | PASS |
| size = 40 mm · [picture](solidcraft/edit-03.png) | 4273.637749400914 / 4273.638 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 4273.637749400913,
    "bounds": [
      [
        0,
        0,
        0
      ],
      [
        44,
        20,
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
        "volume": 4273.637749400915,
        "bounds": [
          [
            0.0,
            -1.7763568394002505e-15,
            0.0
          ],
          [
            44.0,
            20.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 4273.637749400915,
    "bounds": [
      [
        0.0,
        -1.7763568394002505e-15,
        0.0
      ],
      [
        44.0,
        20.0,
        5.0
      ]
    ]
  },
  "step_volume": 4273.637749400968,
  "step_fixed_volume": 4273.637749400967,
  "step_integration_error": 1.821993924383951e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 4273.637749400915 / 4273.638 | PASS |
| size = 25 mm · [picture](mitcad/edit-01.png) | 2773.6377494009143 / 2773.638 | PASS |
| size = 55 mm · [picture](mitcad/edit-02.png) | 5773.637749400914 / 5773.638 | PASS |
| size = 40 mm · [picture](mitcad/edit-03.png) | 4273.637749400915 / 4273.638 | PASS |

All local probe coordinates and expected values are in result.json.
