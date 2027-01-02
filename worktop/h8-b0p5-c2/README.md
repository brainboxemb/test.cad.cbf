# h8-b0p5-c2

All bores, diagonal slots, slot rims and stock corners match the analytical geometry.

Source: CBPF tests/integration/forge/test_combined_worktop_geometry.py

```python
from cbf import Anchor, Axis, Box, Circular, Edges, Outline, Plane, Rectangular, Sketch, Slot

board = Box(220, 180, 8, anchor=Anchor.BOTTOM)
with Sketch(Plane.XZ) as half:
    Outline(0, -1).right(3).up(8.5).line_by(1.5, 1.5).left(4.5).close()

bore = half.revolve(Axis.Y)
bores = bore.pattern(Rectangular(2, 2, x=190, y=60, centered=True))
with Sketch(board.top) as profile:
    Slot(28, 8).at(25, 25).rotate(45)

slots = profile.extrude(through_all=True).pattern(Circular(4))
part = board.chamfer(2, Edges.along(Axis.Z)) - bores - slots
model = part.chamfer(0.5, Edges.between(board.top, slots.side))
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 309059.68753100187,
    "bounds": [
      [
        -110,
        -90,
        0
      ],
      [
        110,
        90,
        8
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
        "volume": 309059.6875309986,
        "bounds": [
          [
            -110.0,
            -90.0,
            0.0
          ],
          [
            110.00000000000001,
            90.0,
            8.00000000000009
          ]
        ]
      }
    ],
    "volume": 309059.6875309986,
    "bounds": [
      [
        -110.0,
        -90.0,
        0.0
      ],
      [
        110.00000000000001,
        90.0,
        8.00000000000009
      ]
    ]
  },
  "step_volume": 309059.68753099866,
  "step_fixed_volume": 309059.6875309986,
  "step_integration_error": 5.42715282120384e-15,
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
    "volume": 309059.68753100187,
    "bounds": [
      [
        -110,
        -90,
        0
      ],
      [
        110,
        90,
        8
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
        "volume": 309059.68753099866,
        "bounds": [
          [
            -110.0,
            -90.0,
            0.0
          ],
          [
            110.0,
            90.0,
            8.000000000000002
          ]
        ]
      }
    ],
    "volume": 309059.68753099866,
    "bounds": [
      [
        -110.0,
        -90.0,
        0.0
      ],
      [
        110.0,
        90.0,
        8.000000000000002
      ]
    ]
  },
  "step_volume": 309059.687530998,
  "step_fixed_volume": 309059.68753099797,
  "step_integration_error": 2.933596119557347e-15,
  "problem": null,
  "assertions": []
}
```
