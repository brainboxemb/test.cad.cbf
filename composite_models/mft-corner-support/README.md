# mft-corner-support

Two frame windows with chamfered upper rims and two orthogonal bolt rows.

Source: https://github.com/brainboxemb/catalog.cad.cbpf/tree/main/models/assemblies/simple_mft_assembly

```python
"""Open-frame corner bracket with two perpendicular fixing walls."""
from cbf import Axis, Box, Cylinder, Edges, Linear, Outline, Plane, Sketch

with Sketch(Plane.XY) as profile:
    Outline(0, 0).right(80).up(20).left(40).up(60).left(40).close()

frame = profile.extrude(24)
foot_x = Box(80, 12, 6).move(x=40, y=-6, z=3)
foot_y = Box(12, 80, 6).move(x=-6, y=40, z=3)
windows = Box(24, 20, 30).move(x=20, y=34, z=12).pattern(Linear(2, y=26))
side_hole = Cylinder(d=8, h=12, axis=Axis.X).move(x=4, y=34, z=14)
front_hole = Cylinder(d=8, h=24, axis=Axis.Y).move(x=55, y=10, z=14)
part = frame + foot_x + foot_y - windows
part = part - side_hole.pattern(Linear(2, y=26)) - front_hole.pattern(Linear(2, x=15))
model = part.chamfer(1, Edges.between(frame.top, windows.side))
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 81574.46631571688,
    "bounds": [
      [
        -12,
        -12,
        0
      ],
      [
        80,
        80,
        24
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
        "volume": 81574.46631571687,
        "bounds": [
          [
            -12.0,
            -12.0,
            0.0
          ],
          [
            80.0,
            80.0,
            24.0
          ]
        ]
      }
    ],
    "volume": 81574.46631571687,
    "bounds": [
      [
        -12.0,
        -12.0,
        0.0
      ],
      [
        80.0,
        80.0,
        24.0
      ]
    ]
  },
  "step_volume": 81574.46631571688,
  "step_fixed_volume": 81574.46631571694,
  "step_integration_error": 2.953345219049389e-15,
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
    "volume": 81574.46631571688,
    "bounds": [
      [
        -12,
        -12,
        0
      ],
      [
        80,
        80,
        24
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
        "volume": 81574.46631571687,
        "bounds": [
          [
            -12.0,
            -12.0,
            0.0
          ],
          [
            80.0,
            80.0,
            24.000000000000004
          ]
        ]
      }
    ],
    "volume": 81574.46631571687,
    "bounds": [
      [
        -12.0,
        -12.0,
        0.0
      ],
      [
        80.0,
        80.0,
        24.000000000000004
      ]
    ]
  },
  "step_volume": 81574.4663157169,
  "step_fixed_volume": 81574.46631571594,
  "step_integration_error": 5.671581513574634e-16,
  "problem": null,
  "assertions": []
}
```
