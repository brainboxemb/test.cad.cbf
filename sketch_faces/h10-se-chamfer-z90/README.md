# h10-se-chamfer-z90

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
model = part.chamfer(2, Edges.between(plate.face("south"), plate.face("east")))
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 7769.256661176919,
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
        "volume": 7769.256661176918,
        "bounds": [
          [
            -10.0,
            -20.0,
            0.0
          ],
          [
            10.000000000000005,
            20.0,
            12.0
          ]
        ]
      }
    ],
    "volume": 7769.256661176918,
    "bounds": [
      [
        -10.0,
        -20.0,
        0.0
      ],
      [
        10.000000000000005,
        20.0,
        12.0
      ]
    ]
  },
  "step_volume": 7769.256661176919,
  "step_fixed_volume": 7769.256661176917,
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
    "volume": 7769.256661176919,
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
        "volume": 7769.256661176918,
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
    "volume": 7769.256661176918,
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
  "step_volume": 7769.256661176918,
  "step_fixed_volume": 7769.256661176935,
  "step_integration_error": 1.7529837230923525e-16,
  "problem": null,
  "assertions": []
}
```
