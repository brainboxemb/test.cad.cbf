# h10-se-fillet-z90

Preserve segment identity through booleans and rotation; modify only the chosen corner.

Source: CBF FACE-01 extended with join/cut and local controls

```python
from cbf import Box, Cylinder, Edges, Outline, Plane, Sketch

with Sketch(Plane.XY) as profile:
    Outline(-20, -10).right(40, name="south").up(20, name="east").left(40, name="north").close(name="west")

plate = profile.extrude(10)
hole = Cylinder(d=6, h=14).move(z=5)
post = Box(6, 6, 4).move(x=12, z=10)
part = plate - hole + post
part = part.rotate(z=90)
model = part.fillet(2, Edges.between(plate.face("south"), plate.face("east")))
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 7780.6725877128165,
    "bounds": [
      [
        -10,
        -20,
        0
      ],
      [
        10,
        20,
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
        "volume": 7780.672587712817,
        "bounds": [
          [
            -10.0,
            -20.0,
            0.0
          ],
          [
            10.0,
            20.0,
            12.0
          ]
        ]
      }
    ],
    "volume": 7780.672587712817,
    "bounds": [
      [
        -10.0,
        -20.0,
        0.0
      ],
      [
        10.0,
        20.0,
        12.0
      ]
    ]
  },
  "step_volume": 7780.672587712816,
  "step_fixed_volume": 7780.672587712816,
  "step_integration_error": 1.9308226515220113e-16,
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
    "volume": 7780.6725877128165,
    "bounds": [
      [
        -10,
        -20,
        0
      ],
      [
        10,
        20,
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
        "volume": 7780.672587712815,
        "bounds": [
          [
            -10.0,
            -20.0,
            0.0
          ],
          [
            10.0,
            20.0,
            12.0
          ]
        ]
      }
    ],
    "volume": 7780.672587712815,
    "bounds": [
      [
        -10.0,
        -20.0,
        0.0
      ],
      [
        10.0,
        20.0,
        12.0
      ]
    ]
  },
  "step_volume": 7780.672587712825,
  "step_fixed_volume": 7780.672587712842,
  "step_integration_error": 1.7529837230923525e-16,
  "problem": null,
  "assertions": []
}
```
