# mounting-posts-explicit-tool

Explicit feature repetition of a hollow tool; documented MitCAD limit.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/pull/61

```python
"""The same hollow tool requested explicitly as a native feature pattern."""
from cbf import Box, Cylinder, Linear

plate = Box(80, 30, 6)
post = Cylinder(d=12, h=12).move(x=-30, z=9)
bore = Cylinder(d=5, h=16).move(x=-30, z=9)
tool = post - bore
joined = plate + tool
model = joined.pattern(tool, Linear(4, x=20))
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
  "expected": [
    1
  ],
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

## mitcad: DOCUMENTED / OPEN

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

Finding: [QF-006](../../findings.md) · documented · raw result: failed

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
  "measured": null,
  "step_volume": null,
  "step_fixed_volume": null,
  "step_integration_error": null,
  "problem": "/__w/test.cad.cbf/test.cad.cbf/cases/feature_chains/mounting-posts-explicit-tool/model.py:9: MitCAD cannot repeat the step of /__w/test.cad.cbf/test.cad.cbf/cases/feature_chains/mounting-posts-explicit-tool/model.py:8, because it cannot cut or join that shape at once. Use a shape without a hole or a round edge of its own, and make those as steps.",
  "assertions": [
    "ASSERT FAILED: {'problem': '/__w/test.cad.cbf/test.cad.cbf/cases/feature_chains/mounting-posts-explicit-tool/model.py:9: MitCAD cannot repeat the step of /__w/test.cad.cbf/test.cad.cbf/cases/feature_chains/mounting-posts-explicit-tool/model.py:8, because it cannot cut or join that shape at once. Use a shape without a hole or a round edge of its own, and make those as steps.', 'exception': 'NotSupportedError', 'stage': 'build', 'cbf_error': True, 'traceback': None, 'seconds': 0.003}"
  ]
}
```

### Actual native feature pattern targets

```json
{
  "expected": [
    1
  ],
  "patterns": [],
  "errors": [
    "Native pattern count: 0, expected 1"
  ]
}
```
