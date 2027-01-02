# vent-plate

Rounded plate, eighteen through-cut vents, all upper rims chamfered.

Source: https://github.com/brainboxemb/catalog.cad.cbpf/tree/main/models/basic/vent_plate

```python
"""Rounded cover with eighteen native through-cut vents and finished entrances."""
from cbf import Anchor, Axis, Box, Edges, Rectangle, Rectangular, Sketch

plate = Box(120, 80, 4, anchor=Anchor.BOTTOM)
plate = plate.fillet(8, Edges.along(Axis.Z))
with Sketch(plate.top) as vent:
    Rectangle(6, 14).at(x=-39, y=-21)

openings = vent.extrude(through_all=True).pattern(Rectangular(6, 3, x=16, y=22))
model = (plate - openings).chamfer(1, Edges.between(plate.top, openings.side))
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 31748.247719318984,
    "bounds": [
      [
        -60,
        -40,
        0
      ],
      [
        60,
        40,
        4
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
        "volume": 31748.247719319053,
        "bounds": [
          [
            -60.0,
            -40.0,
            0.0
          ],
          [
            60.0,
            40.0,
            4.0
          ]
        ]
      }
    ],
    "volume": 31748.247719319053,
    "bounds": [
      [
        -60.0,
        -40.0,
        0.0
      ],
      [
        60.0,
        40.0,
        4.0
      ]
    ]
  },
  "step_volume": 31748.247719319002,
  "step_fixed_volume": 31748.247719318988,
  "step_integration_error": 5.588780863358878e-16,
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
    "volume": 31748.247719318984,
    "bounds": [
      [
        -60,
        -40,
        0
      ],
      [
        60,
        40,
        4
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
        "volume": 31748.24771931897,
        "bounds": [
          [
            -60.0,
            -40.0,
            0.0
          ],
          [
            60.0,
            40.0,
            4.0000000000000036
          ]
        ]
      }
    ],
    "volume": 31748.24771931897,
    "bounds": [
      [
        -60.0,
        -40.0,
        0.0
      ],
      [
        60.0,
        40.0,
        4.0000000000000036
      ]
    ]
  },
  "step_volume": 31748.24771931878,
  "step_fixed_volume": 31748.24771931878,
  "step_integration_error": 4.539743610043012e-16,
  "problem": null,
  "assertions": []
}
```
