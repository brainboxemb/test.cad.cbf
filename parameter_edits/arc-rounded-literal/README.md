# arc-rounded-literal

Control: the same rounded arc with no parameter.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/issues/59

```python
from cbf import Outline, Plane, Sketch

size = 40
with Sketch(Plane.XY) as drawing:
    (
        Outline(0, 0)
        .line_to(size, 0)
        .arc_to(size, 20, through=(size + 4, 10), radius=3)
        .line_to(0, 20)
        .close()
    )

model = drawing.extrude(5)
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
  "step_volume": 4273.637749400914,
  "step_fixed_volume": 4273.637749400914,
  "step_integration_error": 2.108910135922407e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 4273.637749400914 / 4273.638 | PASS |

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
        "volume": 4273.637749400914,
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
    "volume": 4273.637749400914,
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
  "step_volume": 4273.637749400972,
  "step_fixed_volume": 4273.637749400972,
  "step_integration_error": 1.821993924383951e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 4273.637749400914 / 4273.638 | PASS |

All local probe coordinates and expected values are in result.json.
