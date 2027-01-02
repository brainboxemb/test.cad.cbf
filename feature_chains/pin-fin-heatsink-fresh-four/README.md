# pin-fin-heatsink-fresh-four

Fresh four-row heatsink, with every pin joined and finished independently.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/pull/61

```python
"""Sixteen individually joined and rounded pins, without a feature pattern."""
from cbf import Box, Cylinder, Edges

base = Box(80, 60, 6)
model = base
for x in (-24, -8, 8, 24):
    for y in (-21, -7, 7, 21):
        pin = Cylinder(d=6, h=20).move(x=x, y=y, z=11)
        model = model + pin
        model = model.fillet(1, Edges.between(base.top, pin.side))
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 37012.54951611023,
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
        "volume": 37012.549516110215,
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
    "volume": 37012.549516110215,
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
  "step_volume": 37012.54951611024,
  "step_fixed_volume": 37012.54951117546,
  "step_integration_error": 1.1023904859167636e-12,
  "problem": null,
  "assertions": []
}
```

### Actual native feature pattern targets

```json
{
  "expected": [],
  "patterns": [],
  "errors": []
}
```

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 37012.54951611023,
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
        "volume": 37012.54951611024,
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
    "volume": 37012.54951611024,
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
  "step_volume": 37012.5495161102,
  "step_fixed_volume": 37012.54951611019,
  "step_integration_error": 1.4071303795900175e-15,
  "problem": null,
  "assertions": []
}
```

### Actual native feature pattern targets

```json
{
  "expected": [],
  "patterns": [],
  "errors": []
}
```
