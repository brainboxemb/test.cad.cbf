# letter-h

Original native DejaVu Sans Bold H, rotated 90 degrees above the support.

Source: https://github.com/brainboxemb/catalog.cad.cbpf/tree/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/components/acrylic_letter_clamp

```python
"""The catalog's DejaVu Sans Bold H, capital height 60 mm, thickness 3 mm."""
from cbf import Plane, Sketch, Text

with Sketch(Plane.XY.offset(13)) as profile:
    Text("H", height=60, font="DejaVu Sans", bold=True).rotate(90)

model = profile.extrude(3)
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 6370.832763209781,
    "bounds": [
      [
        -30,
        -26.885465505693237,
        13
      ],
      [
        30,
        26.885465505693237,
        16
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
        "volume": 6370.832763209783,
        "bounds": [
          [
            -30.000000000000004,
            -26.885465505693233,
            13.0
          ],
          [
            30.0,
            26.885465505693244,
            16.0
          ]
        ]
      }
    ],
    "volume": 6370.832763209783,
    "bounds": [
      [
        -30.000000000000004,
        -26.885465505693233,
        13.0
      ],
      [
        30.0,
        26.885465505693244,
        16.0
      ]
    ]
  },
  "step_volume": 6370.832763209781,
  "step_fixed_volume": 6370.832763209781,
  "step_integration_error": 2.114280626785909e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 6370.832763209783 / 6370.833 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 6370.832763209781,
    "bounds": [
      [
        -30,
        -26.885465505693237,
        13
      ],
      [
        30,
        26.885465505693237,
        16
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
        "volume": 6370.832763209784,
        "bounds": [
          [
            -30.0,
            -26.885465505693237,
            13.0
          ],
          [
            30.0,
            26.885465505693244,
            16.0
          ]
        ]
      }
    ],
    "volume": 6370.832763209784,
    "bounds": [
      [
        -30.0,
        -26.885465505693237,
        13.0
      ],
      [
        30.0,
        26.885465505693244,
        16.0
      ]
    ]
  },
  "step_volume": 6370.832763209896,
  "step_fixed_volume": 6370.832763209895,
  "step_integration_error": 2.7856554969742394e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 6370.832763209784 / 6370.833 | PASS |

All local probe coordinates and expected values are in result.json.
