# bolted-flange

Revolved hub and bore with six chamfered bolt entrances.

Source: https://github.com/brainboxemb/catalog.cad.cbpf/tree/main/models/basic/bolted_flange

```python
"""Revolved hub flange with a bolt circle and finished bolt-hole entrances."""
from cbf import Axis, Circular, Cylinder, Edges, Outline, Plane, Sketch

with Sketch(Plane.XZ) as profile:
    (
        Outline(12, 0).right(38).up(10)
        .left(28, name="bolt_deck").up(16).left(10).close()
    )

flange = profile.revolve(Axis.Y)
hole = Cylinder(d=9, h=20).move(x=35, z=5)
bolts = hole.pattern(Circular(6))
model = (flange - bolts).chamfer(1, Edges.between(flange.face("bolt_deck"), bolts.side))
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 87198.0456930383,
    "bounds": [
      [
        -50,
        -50,
        0
      ],
      [
        50,
        50,
        26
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
        "volume": 87198.04569303824,
        "bounds": [
          [
            -50.0,
            -50.0,
            0.0
          ],
          [
            50.0,
            50.0,
            26.0
          ]
        ]
      }
    ],
    "volume": 87198.04569303824,
    "bounds": [
      [
        -50.0,
        -50.0,
        0.0
      ],
      [
        50.0,
        50.0,
        26.0
      ]
    ]
  },
  "step_volume": 87198.04569303828,
  "step_fixed_volume": 87198.0456930383,
  "step_integration_error": 5.735359888491607e-16,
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
    "volume": 87198.0456930383,
    "bounds": [
      [
        -50,
        -50,
        0
      ],
      [
        50,
        50,
        26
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
        "volume": 87198.04569303826,
        "bounds": [
          [
            -50.0,
            -50.0,
            0.0
          ],
          [
            50.0,
            50.0,
            26.0
          ]
        ]
      }
    ],
    "volume": 87198.04569303826,
    "bounds": [
      [
        -50.0,
        -50.0,
        0.0
      ],
      [
        50.0,
        50.0,
        26.0
      ]
    ]
  },
  "step_volume": 87198.04569303806,
  "step_fixed_volume": 87198.0456930352,
  "step_integration_error": 5.735359888489699e-16,
  "problem": null,
  "assertions": []
}
```
