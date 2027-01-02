# circular-8-d4

Both rims of every bore are chamfered.

Source: CBPF tests/integration/forge/test_direct_hole_pattern_native.py

```python
from cbf import Cylinder, Circular, Edges

disc = Cylinder(d=60, h=10)
hole = Cylinder(d=4, h=20).move(x=20)
holes = hole.pattern(Circular(8))
part = disc - holes
part = part.chamfer(1, Edges.between(disc.top, holes.side))
model = part.chamfer(1, Edges.between(disc.bottom, holes.side))
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 27151.738107425383,
    "bounds": [
      [
        -30,
        -30,
        -5
      ],
      [
        30,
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
        "volume": 27151.738107425394,
        "bounds": [
          [
            -30.0,
            -30.000000000000004,
            -5.00000000000002
          ],
          [
            30.0,
            30.0,
            5.00000000000002
          ]
        ]
      }
    ],
    "volume": 27151.738107425394,
    "bounds": [
      [
        -30.0,
        -30.000000000000004,
        -5.00000000000002
      ],
      [
        30.0,
        30.0,
        5.00000000000002
      ]
    ]
  },
  "step_volume": 27151.73810742538,
  "step_fixed_volume": 27151.738107425386,
  "step_integration_error": 4.797849137487777e-16,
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
    "volume": 27151.738107425383,
    "bounds": [
      [
        -30,
        -30,
        -5
      ],
      [
        30,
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
        "volume": 27151.738107425397,
        "bounds": [
          [
            -30.0,
            -30.0,
            -5.0
          ],
          [
            30.0,
            30.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 27151.738107425397,
    "bounds": [
      [
        -30.0,
        -30.0,
        -5.0
      ],
      [
        30.0,
        30.0,
        5.0
      ]
    ]
  },
  "step_volume": 27151.73810742519,
  "step_fixed_volume": 27151.738107426787,
  "step_integration_error": 5.997311421871344e-16,
  "problem": null,
  "assertions": []
}
```
