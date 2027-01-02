# r3-hole-2-bottom-fillet-z90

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
model = part.fillet(1, Edges.between(plate.bottom, h1.side))
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 22864.680309832333,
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
        "volume": 22864.680309832333,
        "bounds": [
          [
            -20.000000000000004,
            -30.0,
            -5.000000000000001
          ],
          [
            20.000000000000004,
            30.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 22864.680309832333,
    "bounds": [
      [
        -20.000000000000004,
        -30.0,
        -5.000000000000001
      ],
      [
        20.000000000000004,
        30.0,
        5.0
      ]
    ]
  },
  "step_volume": 22864.68030983233,
  "step_fixed_volume": 22864.680310151416,
  "step_integration_error": 1.078106164634458e-12,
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
    "volume": 22864.680309832333,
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
        "volume": 22864.680309832325,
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
    "volume": 22864.680309832325,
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
  "step_volume": 22864.68030983233,
  "step_fixed_volume": 22864.68030983242,
  "step_integration_error": 4.982437476285374e-16,
  "problem": null,
  "assertions": []
}
```
