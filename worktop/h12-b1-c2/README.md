# h12-b1-c2

All bores, diagonal slots, slot rims and stock corners match the analytical geometry.

Source: CBPF tests/integration/forge/test_combined_worktop_geometry.py

```python
from cbf import Anchor, Axis, Box, Circular, Edges, Outline, Plane, Rectangular, Sketch, Slot

board = Box(220, 180, 12, anchor=Anchor.BOTTOM)
with Sketch(Plane.XZ) as half:
    Outline(0, -1).right(3).up(12).line_by(2, 2).left(5).close()

bore = half.revolve(Axis.Y)
bores = bore.pattern(Rectangular(2, 2, x=190, y=60, centered=True))
with Sketch(board.top) as profile:
    Slot(28, 8).at(25, 25).rotate(45)

slots = profile.extrude(through_all=True).pattern(Circular(4))
part = board.chamfer(2, Edges.along(Axis.Z)) - bores - slots
model = part.chamfer(1, Edges.between(board.top, slots.side))
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 463477.74664098216,
    "bounds": [
      [
        -110,
        -90,
        0
      ],
      [
        110,
        90,
        12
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
        "volume": 463477.7466409772,
        "bounds": [
          [
            -110.00000000000001,
            -90.0,
            -1.7763568394002532e-15
          ],
          [
            110.0,
            90.0,
            12.000000000000044
          ]
        ]
      }
    ],
    "volume": 463477.7466409772,
    "bounds": [
      [
        -110.00000000000001,
        -90.0,
        -1.7763568394002532e-15
      ],
      [
        110.0,
        90.0,
        12.000000000000044
      ]
    ]
  },
  "step_volume": 463477.7466409771,
  "step_fixed_volume": 463477.746640977,
  "step_integration_error": 3.385251375129918e-15,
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
    "volume": 463477.74664098216,
    "bounds": [
      [
        -110,
        -90,
        0
      ],
      [
        110,
        90,
        12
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
        "volume": 463477.7466409773,
        "bounds": [
          [
            -110.0,
            -90.0,
            0.0
          ],
          [
            110.0,
            90.0,
            12.000000000000004
          ]
        ]
      }
    ],
    "volume": 463477.7466409773,
    "bounds": [
      [
        -110.0,
        -90.0,
        0.0
      ],
      [
        110.0,
        90.0,
        12.000000000000004
      ]
    ]
  },
  "step_volume": 463477.7466409751,
  "step_fixed_volume": 463477.7466409753,
  "step_integration_error": 5.754563102446366e-15,
  "problem": null,
  "assertions": []
}
```
