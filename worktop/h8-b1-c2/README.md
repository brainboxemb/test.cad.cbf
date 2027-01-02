# h8-b1-c2

All bores, diagonal slots, slot rims and stock corners match the analytical geometry.

Source: CBPF tests/integration/forge/test_combined_worktop_geometry.py

```python
from cbf import Anchor, Axis, Box, Circular, Edges, Outline, Plane, Rectangular, Sketch, Slot

board = Box(220, 180, 8, anchor=Anchor.BOTTOM)
with Sketch(Plane.XZ) as half:
    Outline(0, -1).right(3).up(8).line_by(2, 2).left(5).close()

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
    "volume": 308926.38370241807,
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
        "volume": 308926.3837024151,
        "bounds": [
          [
            -110.0,
            -90.0,
            0.0
          ],
          [
            110.00000000000001,
            90.0,
            8.000000000000043
          ]
        ]
      }
    ],
    "volume": 308926.3837024151,
    "bounds": [
      [
        -110.0,
        -90.0,
        0.0
      ],
      [
        110.00000000000001,
        90.0,
        8.000000000000043
      ]
    ]
  },
  "step_volume": 308926.3837024148,
  "step_fixed_volume": 308926.38370241475,
  "step_integration_error": 1.0623808804435394e-15,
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
    "volume": 308926.38370241807,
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
        "volume": 308926.38370241487,
        "bounds": [
          [
            -110.0,
            -90.0,
            0.0
          ],
          [
            110.0,
            90.0,
            8.000000000000005
          ]
        ]
      }
    ],
    "volume": 308926.38370241487,
    "bounds": [
      [
        -110.0,
        -90.0,
        0.0
      ],
      [
        110.0,
        90.0,
        8.000000000000005
      ]
    ]
  },
  "step_volume": 308926.38370241347,
  "step_fixed_volume": 308926.3837024136,
  "step_integration_error": 2.833015681176979e-15,
  "problem": null,
  "assertions": []
}
```
