# h5-ne-fillet-z90

Preserve segment identity through booleans and rotation; modify only the chosen corner.

Source: CBF FACE-01 extended with join/cut and local controls

```python
from cbf import Box, Cylinder, Edges, Outline, Plane, Sketch

with Sketch(Plane.XY) as profile:
    Outline(-20, -10).right(40, name="south").up(20, name="east").left(40, name="north").close(name="west")

plate = profile.extrude(5)
hole = Cylinder(d=6, h=9).move(z=2.5)
post = Box(6, 6, 4).move(x=12, z=5)
part = plate - hole + post
part = part.rotate(z=90)
model = part.fillet(2, Edges.between(plate.face("north"), plate.face("east")))
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 3926.3362938564082,
    "bounds": [
      [
        -10,
        -20,
        0
      ],
      [
        10,
        20,
        7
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
        "volume": 3926.336293856408,
        "bounds": [
          [
            -10.0,
            -20.0,
            -8.881784197001252e-16
          ],
          [
            10.0,
            20.0,
            7.0
          ]
        ]
      }
    ],
    "volume": 3926.336293856408,
    "bounds": [
      [
        -10.0,
        -20.0,
        -8.881784197001252e-16
      ],
      [
        10.0,
        20.0,
        7.0
      ]
    ]
  },
  "step_volume": 3926.3362938564082,
  "step_fixed_volume": 3926.3362938564087,
  "step_integration_error": 3.1847881503212648e-16,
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
    "volume": 3926.3362938564082,
    "bounds": [
      [
        -10,
        -20,
        0
      ],
      [
        10,
        20,
        7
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
        "volume": 3926.3362938564073,
        "bounds": [
          [
            -10.0,
            -20.0,
            0.0
          ],
          [
            10.0,
            20.0,
            7.0
          ]
        ]
      }
    ],
    "volume": 3926.3362938564073,
    "bounds": [
      [
        -10.0,
        -20.0,
        0.0
      ],
      [
        10.0,
        20.0,
        7.0
      ]
    ]
  },
  "step_volume": 3926.3362938564114,
  "step_fixed_volume": 3926.3362938564196,
  "step_integration_error": 3.7695462891419415e-16,
  "problem": null,
  "assertions": []
}
```
