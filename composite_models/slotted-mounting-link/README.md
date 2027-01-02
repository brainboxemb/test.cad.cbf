# slotted-mounting-link

Raised slot collar and bored tower joined to a capsule base.

Source: https://github.com/brainboxemb/catalog.cad.cbpf/tree/main/models/basic/slotted_mounting_link

```python
"""Mounting link with raised slot rim and a bored bearing tower."""
from cbf import Cylinder, Plane, Sketch, Slot

with Sketch(Plane.XY) as base_outline:
    Slot(52, 20).at(x=16)

base = base_outline.extrude(8)
tower = Cylinder(d=20, h=12).move(x=32, z=14)

with Sketch(Plane.XY.offset(8)) as rim_outline:
    Slot(24, 10).at(x=7)

rim = rim_outline.extrude(3)
with Sketch(Plane.XY) as slot_outline:
    Slot(20, 6).at(x=7)

slot = slot_outline.extrude(through_all=True)
bore = Cylinder(d=14, h=40).move(x=32, z=10)
model = (base + tower + rim - bore) - slot
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 7745.026282975434,
    "bounds": [
      [
        -10,
        -10,
        0
      ],
      [
        42,
        10,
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
        "volume": 7745.026282975434,
        "bounds": [
          [
            -10.0,
            -10.000000000000004,
            0.0
          ],
          [
            42.0,
            10.000000000000007,
            20.000000000000004
          ]
        ]
      }
    ],
    "volume": 7745.026282975434,
    "bounds": [
      [
        -10.0,
        -10.000000000000004,
        0.0
      ],
      [
        42.0,
        10.000000000000007,
        20.000000000000004
      ]
    ]
  },
  "step_volume": 7745.026282975438,
  "step_fixed_volume": 7745.026282975436,
  "step_integration_error": 4.154193869666635e-16,
  "problem": null,
  "assertions": []
}
```

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 7745.026282975434,
    "bounds": [
      [
        -10,
        -10,
        0
      ],
      [
        42,
        10,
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
        "volume": 7745.026282975436,
        "bounds": [
          [
            -10.0,
            -10.0000001,
            -1e-07
          ],
          [
            42.0000001,
            10.0000001,
            20.0000001
          ]
        ]
      }
    ],
    "volume": 7745.026282975436,
    "bounds": [
      [
        -10.0,
        -10.0000001,
        -1e-07
      ],
      [
        42.0000001,
        10.0000001,
        20.0000001
      ]
    ]
  },
  "step_volume": 7745.026282974681,
  "step_fixed_volume": 7745.026282974202,
  "step_integration_error": 5.075305255429286e-16,
  "problem": null,
  "assertions": []
}
```
