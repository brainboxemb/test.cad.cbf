# asymmetric-mirror

The reflected L-shaped opening preserves its Y coordinates and handedness.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/blob/cb2b15fa9f773b11454d6a43e35eeae9f8c9cacc/docs/architecture/through.md

```python
"""An asymmetric L-shaped through cut reflected in YZ."""
from cbf import Box, Outline, Plane, Sketch

plate = Box(80, 60, 10)
with Sketch(plate.top) as profile:
    Outline(-28, -20).right(14).up(5).left(8).up(9).left(6).close()

opening = profile.extrude(through_all=True)
model = plate - opening - opening.mirror(Plane.YZ)
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 45520,
    "bounds": [
      [
        -40,
        -30,
        -5
      ],
      [
        40,
        30,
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
        "volume": 45519.99999999999,
        "bounds": [
          [
            -40.0,
            -30.0,
            -5.0
          ],
          [
            40.0,
            30.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 45519.99999999999,
    "bounds": [
      [
        -40.0,
        -30.0,
        -5.0
      ],
      [
        40.0,
        30.0,
        5.0
      ]
    ]
  },
  "step_volume": 45520.0,
  "step_fixed_volume": 45520.0,
  "step_integration_error": 2.8047739569477627e-16,
  "problem": null,
  "assertions": []
}
```

## mitcad: UNEXPECTED PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

Finding: [QF-004-ASYMMETRIC](../../findings.md) · documented · raw result: passed

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 45520,
    "bounds": [
      [
        -40,
        -30,
        -5
      ],
      [
        40,
        30,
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
        "volume": 45520.0,
        "bounds": [
          [
            -40.0,
            -30.0,
            -5.0
          ],
          [
            40.0,
            30.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 45520.0,
    "bounds": [
      [
        -40.0,
        -30.0,
        -5.0
      ],
      [
        40.0,
        30.0,
        5.0
      ]
    ]
  },
  "step_volume": 45520.00000000001,
  "step_fixed_volume": 45519.99999999999,
  "step_integration_error": 2.8047739569477627e-16,
  "problem": null,
  "assertions": []
}
```
