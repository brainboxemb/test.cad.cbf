# counterbored-flange

Repeat all three bolt steps; changing count must move all bores and entrances.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/pull/61

```python
"""One bolt feature chain: through bore, counterbore and entry chamfer."""
from cbf import Circular, Cylinder, Edges, Parameter, Type

bolt_count = Parameter(4, Type.COUNT)
deck = Cylinder(d=100, h=16)
hub = Cylinder(d=44, h=12).move(z=14)
flange = deck + hub - Cylinder(d=24, h=40).move(z=6)

bolt = Cylinder(d=6, h=30).move(x=35)
counter = Cylinder(d=12, h=10).move(x=35, z=8)
drilled = flange - bolt
stepped = drilled - counter
finished = stepped.chamfer(1, Edges.between(deck.top, counter.side))
model = finished.pattern([bolt, counter, finished], Circular(bolt_count))
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 127657.57028107006,
    "bounds": [
      [
        -50,
        -50,
        -8
      ],
      [
        50,
        50,
        20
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
        "volume": 127657.57028107007,
        "bounds": [
          [
            -49.99999999999999,
            -50.0,
            -8.000000000000004
          ],
          [
            50.0,
            50.0,
            20.000000000000004
          ]
        ]
      }
    ],
    "volume": 127657.57028107007,
    "bounds": [
      [
        -49.99999999999999,
        -50.0,
        -8.000000000000004
      ],
      [
        50.0,
        50.0,
        20.000000000000004
      ]
    ]
  },
  "step_volume": 127657.57028107007,
  "step_fixed_volume": 127657.57028107007,
  "step_integration_error": 5.654319433712899e-16,
  "problem": null,
  "assertions": []
}
```

### Actual native feature pattern targets

```json
{
  "expected": [
    3
  ],
  "patterns": [
    {
      "command": "solid.pattern.circular",
      "features": [
        "Cut 1",
        "Cut 2",
        "Chamfer 1"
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
| As built | 127657.57028107007 / 127657.570 | PASS |
| bolt_count = 6 · [picture](solidcraft/edit-01.png) | 125864.76807342151 / 125864.768 | PASS |
| bolt_count = 3 · [picture](solidcraft/edit-02.png) | 128553.97138489438 / 128553.971 | PASS |
| bolt_count = 8 · [picture](solidcraft/edit-03.png) | 124071.96586577286 / 124071.966 | PASS |
| bolt_count = 4 · [picture](solidcraft/edit-04.png) | 127657.57028107007 / 127657.570 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 127657.57028107006,
    "bounds": [
      [
        -50,
        -50,
        -8
      ],
      [
        50,
        50,
        20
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
        "volume": 127657.57028107,
        "bounds": [
          [
            -50.0,
            -50.0,
            -8.0
          ],
          [
            50.0,
            50.0,
            20.0
          ]
        ]
      }
    ],
    "volume": 127657.57028107,
    "bounds": [
      [
        -50.0,
        -50.0,
        -8.0
      ],
      [
        50.0,
        50.0,
        20.0
      ]
    ]
  },
  "step_volume": 127657.57028106974,
  "step_fixed_volume": 127657.57028107494,
  "step_integration_error": 3.7695462891419543e-16,
  "problem": null,
  "assertions": []
}
```

### Actual native feature pattern targets

```json
{
  "expected": [
    3
  ],
  "patterns": [
    {
      "command": "circular_pattern",
      "features": [
        "F5",
        "F6",
        "F7"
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
| As built | 127657.57028107 / 127657.570 | PASS |
| bolt_count = 6 · [picture](mitcad/edit-01.png) | 125864.76807342145 / 125864.768 | PASS |
| bolt_count = 3 · [picture](mitcad/edit-02.png) | 128553.97138489434 / 128553.971 | PASS |
| bolt_count = 8 · [picture](mitcad/edit-03.png) | 124071.96586577283 / 124071.966 | PASS |
| bolt_count = 4 · [picture](mitcad/edit-04.png) | 127657.57028107 / 127657.570 | PASS |

All local probe coordinates and expected values are in result.json.
