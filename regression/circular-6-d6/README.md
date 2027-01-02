# circular-6-d6

Both rims of every bore are chamfered.

Source: CBPF tests/integration/forge/test_direct_hole_pattern_native.py

```python
from cbf import Cylinder, Circular, Edges

disc = Cylinder(d=60, h=10)
hole = Cylinder(d=6, h=20).move(x=20)
holes = hole.pattern(Circular(6))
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
    "volume": 26452.210143226057,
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
        "volume": 26452.210143226042,
        "bounds": [
          [
            -30.0,
            -30.000000000000004,
            -5.000000000000043
          ],
          [
            30.0,
            30.0,
            5.000000000000043
          ]
        ]
      }
    ],
    "volume": 26452.210143226042,
    "bounds": [
      [
        -30.0,
        -30.000000000000004,
        -5.000000000000043
      ],
      [
        30.0,
        30.0,
        5.000000000000043
      ]
    ]
  },
  "step_volume": 26452.21014322605,
  "step_fixed_volume": 26452.21014322605,
  "step_integration_error": 5.140552647308394e-16,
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
    "volume": 26452.210143226057,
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
        "volume": 26452.21014322606,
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
    "volume": 26452.21014322606,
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
  "step_volume": 26452.210143225668,
  "step_fixed_volume": 26452.2101432273,
  "step_integration_error": 8.567587745545396e-16,
  "problem": null,
  "assertions": []
}
```
