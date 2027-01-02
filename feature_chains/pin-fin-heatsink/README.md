# pin-fin-heatsink

Repeat joined pins and root fillets; growing the grid must add finished pins.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/pull/61

```python
"""Repeated joined pins with root fillets, including changes to grid row count."""
from cbf import Box, Cylinder, Edges, Parameter, Rectangular, Type

rows = Parameter(3, Type.COUNT)
base = Box(80, 60, 6)
pin = Cylinder(d=6, h=20).move(x=-24, y=-21, z=11)
joined = base + pin
rounded = joined.fillet(1, Edges.between(base.top, pin.side))
model = rounded.pattern([pin, rounded], Rectangular(4, rows, x=16, y=14))
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 34959.412137082676,
    "bounds": [
      [
        -40,
        -30,
        -3
      ],
      [
        40,
        30,
        21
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
        "volume": 34959.41213708266,
        "bounds": [
          [
            -40.0,
            -30.0,
            -3.0
          ],
          [
            40.0,
            30.0,
            21.0
          ]
        ]
      }
    ],
    "volume": 34959.41213708266,
    "bounds": [
      [
        -40.0,
        -30.0,
        -3.0
      ],
      [
        40.0,
        30.0,
        21.0
      ]
    ]
  },
  "step_volume": 34959.412137082654,
  "step_fixed_volume": 34959.41213439889,
  "step_integration_error": 1.3538532194507615e-12,
  "problem": null,
  "assertions": []
}
```

### Actual native feature pattern targets

```json
{
  "expected": [
    2
  ],
  "patterns": [
    {
      "command": "solid.pattern.rectangular",
      "features": [
        "Join 1",
        "Fillet 1"
      ],
      "bodies": []
    }
  ],
  "errors": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 34959.41213708266 / 34959.412 | PASS |
| rows = 4 · [picture](solidcraft/edit-01.png) | 37012.549516110215 / 37012.550 | PASS |
| rows = 2 · [picture](solidcraft/edit-02.png) | 32906.27475805511 / 32906.275 | PASS |
| rows = 3 · [picture](solidcraft/edit-03.png) | 34959.41213708266 / 34959.412 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 34959.412137082676,
    "bounds": [
      [
        -40,
        -30,
        -3
      ],
      [
        40,
        30,
        21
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
        "volume": 34959.412137082734,
        "bounds": [
          [
            -40.0,
            -30.0,
            -3.0
          ],
          [
            40.0,
            30.0,
            21.0
          ]
        ]
      }
    ],
    "volume": 34959.412137082734,
    "bounds": [
      [
        -40.0,
        -30.0,
        -3.0
      ],
      [
        40.0,
        30.0,
        21.0
      ]
    ]
  },
  "step_volume": 34959.41213708268,
  "step_fixed_volume": 34959.41213708265,
  "step_integration_error": 6.512455872512046e-16,
  "problem": null,
  "assertions": []
}
```

### Actual native feature pattern targets

```json
{
  "expected": [
    2
  ],
  "patterns": [
    {
      "command": "rectangular_pattern",
      "features": [
        "F2",
        "F3"
      ],
      "bodies": []
    }
  ],
  "errors": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 34959.412137082734 / 34959.412 | PASS |
| rows = 4 · [picture](mitcad/edit-01.png) | 37012.54951611024 / 37012.550 | PASS |
| rows = 2 · [picture](mitcad/edit-02.png) | 32906.27475805512 / 32906.275 | PASS |
| rows = 3 · [picture](mitcad/edit-03.png) | 34959.412137082734 / 34959.412 | PASS |

All local probe coordinates and expected values are in result.json.
