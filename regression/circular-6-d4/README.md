# circular-6-d4

Both rims of every bore are chamfered.

Source: CBPF tests/integration/forge/test_direct_hole_pattern_native.py

```python
from cbf import Cylinder, Circular, Edges

disc = Cylinder(d=60, h=10)
hole = Cylinder(d=4, h=20).move(x=20)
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
    "volume": 27432.38705114607,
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
        "volume": 27432.387051146085,
        "bounds": [
          [
            -30.0,
            -30.000000000000004,
            -5.000000000000016
          ],
          [
            30.0,
            30.0,
            5.000000000000016
          ]
        ]
      }
    ],
    "volume": 27432.387051146085,
    "bounds": [
      [
        -30.0,
        -30.000000000000004,
        -5.000000000000016
      ],
      [
        30.0,
        30.0,
        5.000000000000016
      ]
    ]
  },
  "step_volume": 27432.387051146077,
  "step_fixed_volume": 27432.387051146074,
  "step_integration_error": 4.240739575284695e-16,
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
    "volume": 27432.38705114607,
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
        "volume": 27432.387051146085,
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
    "volume": 27432.387051146085,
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
  "step_volume": 27432.387051145957,
  "step_fixed_volume": 27432.387051147405,
  "step_integration_error": 8.396235990619878e-16,
  "problem": null,
  "assertions": []
}
```
