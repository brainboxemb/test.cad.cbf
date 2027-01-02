# h10-b0p5-c4

All bores, diagonal slots, slot rims and stock corners match the analytical geometry.

Source: CBPF tests/integration/forge/test_combined_worktop_geometry.py

```python
from cbf import Anchor, Axis, Box, Circular, Edges, Outline, Plane, Rectangular, Sketch, Slot

board = Box(220, 180, 10, anchor=Anchor.BOTTOM)
with Sketch(Plane.XZ) as half:
    Outline(0, -1).right(3).up(10.5).line_by(1.5, 1.5).left(4.5).close()

bore = half.revolve(Axis.Y)
bores = bore.pattern(Rectangular(2, 2, x=190, y=60, centered=True))
with Sketch(board.top) as profile:
    Slot(28, 8).at(25, 25).rotate(45)

slots = profile.extrude(through_all=True).pattern(Circular(4))
part = board.chamfer(4, Edges.along(Axis.Z)) - bores - slots
model = part.chamfer(0.5, Edges.between(board.top, slots.side))
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 386095.3690002839,
    "bounds": [
      [
        -110,
        -90,
        0
      ],
      [
        110,
        90,
        10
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
        "volume": 386095.3690002799,
        "bounds": [
          [
            -110.00000000000001,
            -90.00000000000001,
            0.0
          ],
          [
            110.0,
            90.0,
            10.000000000000044
          ]
        ]
      }
    ],
    "volume": 386095.3690002799,
    "bounds": [
      [
        -110.00000000000001,
        -90.00000000000001,
        0.0
      ],
      [
        110.0,
        90.0,
        10.000000000000044
      ]
    ]
  },
  "step_volume": 386095.36900027975,
  "step_fixed_volume": 386095.3690002798,
  "step_integration_error": 4.9577774420693745e-14,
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
    "volume": 386095.3690002839,
    "bounds": [
      [
        -110,
        -90,
        0
      ],
      [
        110,
        90,
        10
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
        "volume": 386095.3690002792,
        "bounds": [
          [
            -110.0,
            -90.0,
            0.0
          ],
          [
            110.0,
            90.0,
            10.000000000000002
          ]
        ]
      }
    ],
    "volume": 386095.3690002792,
    "bounds": [
      [
        -110.0,
        -90.0,
        0.0
      ],
      [
        110.0,
        90.0,
        10.000000000000002
      ]
    ]
  },
  "step_volume": 386095.369000279,
  "step_fixed_volume": 386095.36900027905,
  "step_integration_error": 5.911196181259728e-14,
  "problem": null,
  "assertions": []
}
```
