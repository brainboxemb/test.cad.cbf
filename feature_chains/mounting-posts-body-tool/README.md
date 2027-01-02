# mounting-posts-body-tool

A hollow tool uses the supported fixed-count fallback.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/pull/61

```python
"""A hollow post as a separate tool: the fixed-count shorthand must work."""
from cbf import Box, Cylinder, Linear

plate = Box(80, 30, 6)
post = Cylinder(d=12, h=12).move(x=-30, z=9)
bore = Cylinder(d=5, h=16).move(x=-30, z=9)
tool = post - bore
model = plate + tool.pattern(Linear(4, x=20))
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
        "volume": 18886.194309326213,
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
    "volume": 18886.194309326213,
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
  "step_fixed_volume": 18886.19430932622,
  "step_integration_error": 4.0711099922732843e-16,
  "problem": null,
  "assertions": []
}
```

### Actual native feature pattern targets

```json
{
  "expected": [],
  "patterns": [
    {
      "command": "solid.pattern.rectangular",
      "features": [
        "Join 1"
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
  "step_integration_error": 7.460698725481052e-16,
  "problem": null,
  "assertions": []
}
```

### Actual native feature pattern targets

```json
{
  "expected": [],
  "patterns": [
    {
      "command": "rectangular_pattern",
      "features": [],
      "bodies": [
        "F2.b0"
      ]
    }
  ],
  "errors": []
}
```
