# circular-4-d6

Both rims of every bore are chamfered.

Source: CBPF tests/integration/forge/test_direct_hole_pattern_native.py

```python
from cbf import Cylinder, Circular, Edges

disc = Cylinder(d=60, h=10)
hole = Cylinder(d=6, h=20).move(x=20)
holes = hole.pattern(Circular(4))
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
    "volume": 27059.58472292008,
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
        "volume": 27059.584722920077,
        "bounds": [
          [
            -30.0,
            -30.000000000000004,
            -5.0000000000000115
          ],
          [
            30.0,
            30.0,
            5.0000000000000115
          ]
        ]
      }
    ],
    "volume": 27059.584722920077,
    "bounds": [
      [
        -30.0,
        -30.000000000000004,
        -5.0000000000000115
      ],
      [
        30.0,
        30.0,
        5.0000000000000115
      ]
    ]
  },
  "step_volume": 27059.58472292008,
  "step_fixed_volume": 27059.584722920084,
  "step_integration_error": 3.769546289141943e-16,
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
    "volume": 27059.58472292008,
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
        "volume": 27059.58472292009,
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
    "volume": 27059.58472292009,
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
  "step_volume": 27059.58472291987,
  "step_fixed_volume": 27059.58472292131,
  "step_integration_error": 6.854070196436328e-16,
  "problem": null,
  "assertions": []
}
```
