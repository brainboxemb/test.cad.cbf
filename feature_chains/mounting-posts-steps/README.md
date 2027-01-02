# mounting-posts-steps

Join and cut steps should repeat together rather than copy a composite tool.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/pull/61

```python
"""The joined cylinder and its bore are separate steps of one pattern."""
from cbf import Box, Cylinder, Linear

plate = Box(80, 30, 6)
post = Cylinder(d=12, h=12).move(x=-30, z=9)
bore = Cylinder(d=5, h=12).move(x=-30, z=9)
joined = plate + post
drilled = joined - bore
model = drilled.pattern([post, bore], Linear(4, x=20))
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 18886.194309326223,
    "bounds": [
      [
        -40,
        -15,
        -3
      ],
      [
        40,
        15,
        15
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
        "volume": 18886.194309326227,
        "bounds": [
          [
            -40.0,
            -15.0,
            -3.0
          ],
          [
            40.0,
            15.0,
            15.0
          ]
        ]
      }
    ],
    "volume": 18886.194309326227,
    "bounds": [
      [
        -40.0,
        -15.0,
        -3.0
      ],
      [
        40.0,
        15.0,
        15.0
      ]
    ]
  },
  "step_volume": 18886.19430932622,
  "step_fixed_volume": 18886.194309326216,
  "step_integration_error": 4.0711099922732725e-16,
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
        "Cut 1"
      ],
      "bodies": []
    }
  ],
  "errors": []
}
```

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 18886.194309326223,
    "bounds": [
      [
        -40,
        -15,
        -3
      ],
      [
        40,
        15,
        15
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
        "volume": 18886.19430932623,
        "bounds": [
          [
            -40.0,
            -15.0,
            -3.0
          ],
          [
            40.0,
            15.0,
            15.0
          ]
        ]
      }
    ],
    "volume": 18886.19430932623,
    "bounds": [
      [
        -40.0,
        -15.0,
        -3.0
      ],
      [
        40.0,
        15.0,
        15.0
      ]
    ]
  },
  "step_volume": 18886.194309326223,
  "step_fixed_volume": 18886.194309326358,
  "step_integration_error": 3.3177092720315953e-16,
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
