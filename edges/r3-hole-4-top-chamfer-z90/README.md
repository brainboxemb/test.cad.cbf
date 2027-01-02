# r3-hole-4-top-chamfer-z90

Only the named rim may change; all other rims remain sharp.

Source: CBF EDGE-04 extended with local material checks

```python
from cbf import Box, Cylinder, Edges

plate = Box(60, 40, 10)
h0 = Cylinder(d=6, h=20).move(x=-12, y=-8)
h1 = Cylinder(d=6, h=20).move(x=12, y=-8)
h2 = Cylinder(d=6, h=20).move(x=-12, y=8)
h3 = Cylinder(d=6, h=20).move(x=12, y=8)
part = plate - h0 - h1 - h2 - h3
part = part.rotate(z=90)
model = part.chamfer(1, Edges.between(plate.top, h3.side))
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 22858.55466919571,
    "bounds": [
      [
        -20,
        -30,
        -5
      ],
      [
        20,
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
        "volume": 22858.55466919571,
        "bounds": [
          [
            -20.000000000000004,
            -30.0,
            -5.0
          ],
          [
            20.000000000000004,
            30.0,
            5.000000000000002
          ]
        ]
      }
    ],
    "volume": 22858.55466919571,
    "bounds": [
      [
        -20.000000000000004,
        -30.0,
        -5.0
      ],
      [
        20.000000000000004,
        30.0,
        5.000000000000002
      ]
    ]
  },
  "step_volume": 22858.554669195706,
  "step_fixed_volume": 22858.554669195706,
  "step_integration_error": 5.654319433712919e-16,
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
    "volume": 22858.55466919571,
    "bounds": [
      [
        -20,
        -30,
        -5
      ],
      [
        20,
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
        "volume": 22858.554669195702,
        "bounds": [
          [
            -20.0,
            -30.0,
            -5.0
          ],
          [
            20.0,
            30.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 22858.554669195702,
    "bounds": [
      [
        -20.0,
        -30.0,
        -5.0
      ],
      [
        20.0,
        30.0,
        5.0
      ]
    ]
  },
  "step_volume": 22858.55466919568,
  "step_fixed_volume": 22858.55466919578,
  "step_integration_error": 4.950161808543262e-16,
  "problem": null,
  "assertions": []
}
```
