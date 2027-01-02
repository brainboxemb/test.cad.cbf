# mirror-row4-image-bottom-z0

Select the complete named row, never the equal mirrored row.

Source: CBF MIRROR-02 and PATTERN-03 extended

```python
from cbf import Box, Cylinder, Linear, Plane, Edges

plate = Box(100, 60, 10)
seed = Cylinder(d=6, h=20).move(x=-30, y=12)
row = seed.pattern(Linear(4, x=20))
image = row.mirror(Plane.XZ)
part = plate - row - image
model = part.chamfer(1, Edges.between(plate.bottom, image.side))
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 57696.16538736749,
    "bounds": [
      [
        -50,
        -30,
        -5
      ],
      [
        50,
        30,
        5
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
        "volume": 57696.16538736747,
        "bounds": [
          [
            -50.0,
            -30.0,
            -5.000000000000026
          ],
          [
            50.0,
            30.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 57696.16538736747,
    "bounds": [
      [
        -50.0,
        -30.0,
        -5.000000000000026
      ],
      [
        50.0,
        30.0,
        5.0
      ]
    ]
  },
  "step_volume": 57696.16538736749,
  "step_fixed_volume": 57696.16538736749,
  "step_integration_error": 1.256579536008493e-15,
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
    "volume": 57696.16538736749,
    "bounds": [
      [
        -50,
        -30,
        -5
      ],
      [
        50,
        30,
        5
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
        "volume": 57696.165387367524,
        "bounds": [
          [
            -50.0,
            -30.0,
            -5.0
          ],
          [
            50.0,
            30.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 57696.165387367524,
    "bounds": [
      [
        -50.0,
        -30.0,
        -5.0
      ],
      [
        50.0,
        30.0,
        5.0
      ]
    ]
  },
  "step_volume": 57696.16538736741,
  "step_fixed_volume": 57696.165387367386,
  "step_integration_error": 9.424346520167519e-16,
  "problem": null,
  "assertions": []
}
```
