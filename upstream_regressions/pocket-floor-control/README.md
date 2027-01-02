# pocket-floor-control

A through bore at the pocket center must leave the same material.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/issues/90

```python
"""Drill the same bore before removing the pocket."""
from cbf import Anchor, Box

plate = Box(16, 30, 6, anchor=Anchor.TOP)
pocket = Box(16, 12, 2, anchor=Anchor.TOP)
model = plate.hole(plate.top, d=3) - pocket
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 2467.725666117692,
    "bounds": [
      [
        -8,
        -15,
        -6
      ],
      [
        8,
        15,
        0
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
        "volume": 2467.725666117692,
        "bounds": [
          [
            -8.0,
            -15.0,
            -6.0
          ],
          [
            8.0,
            15.0,
            0.0
          ]
        ]
      }
    ],
    "volume": 2467.725666117692,
    "bounds": [
      [
        -8.0,
        -15.0,
        -6.0
      ],
      [
        8.0,
        15.0,
        0.0
      ]
    ]
  },
  "step_volume": 2467.725666117692,
  "step_fixed_volume": 2467.725666117692,
  "step_integration_error": 2.0153015283953558e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 2467.725666117692 / 2467.726 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 2467.725666117692,
    "bounds": [
      [
        -8,
        -15,
        -6
      ],
      [
        8,
        15,
        0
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
        "volume": 2467.7256661176916,
        "bounds": [
          [
            -8.0,
            -15.0,
            -6.0
          ],
          [
            8.0,
            15.0,
            0.0
          ]
        ]
      }
    ],
    "volume": 2467.7256661176916,
    "bounds": [
      [
        -8.0,
        -15.0,
        -6.0
      ],
      [
        8.0,
        15.0,
        0.0
      ]
    ]
  },
  "step_volume": 2467.7256661176916,
  "step_fixed_volume": 2467.725666117693,
  "step_integration_error": 3.7695462891419444e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 2467.7256661176916 / 2467.726 | PASS |

All local probe coordinates and expected values are in result.json.
