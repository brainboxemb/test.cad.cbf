# pocket-floor-hole

A through bore at the pocket center must leave the same material.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/issues/90

```python
"""Original CBF issue #90: drill from the surviving pocket floor."""
from cbf import Anchor, Box

plate = Box(16, 30, 6, anchor=Anchor.TOP)
pocket = Box(16, 12, 2, anchor=Anchor.TOP)
model = (plate - pocket).hole(pocket.bottom, d=3)
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 2467.725666117692,
    "bounds": [
      [
        -8,
        -15,
        -6
      ],
      [
        8,
        15,
        0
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
        "volume": 2467.725666117692,
        "bounds": [
          [
            -8.0,
            -15.0,
            -6.0
          ],
          [
            8.0,
            15.0,
            0.0
          ]
        ]
      }
    ],
    "volume": 2467.725666117692,
    "bounds": [
      [
        -8.0,
        -15.0,
        -6.0
      ],
      [
        8.0,
        15.0,
        0.0
      ]
    ]
  },
  "step_volume": 2467.725666117692,
  "step_fixed_volume": 2467.725666117692,
  "step_integration_error": 2.0153015283953558e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 2467.725666117692 / 2467.726 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: DOCUMENTED / OPEN

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

Finding: [QF-011](../../findings.md) · documented · raw result: failed

```json
{
  "expected": {
    "volume": 2467.725666117692,
    "bounds": [
      [
        -8,
        -15,
        -6
      ],
      [
        8,
        15,
        0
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
  "problem": "/__w/test.cad.cbf/test.cad.cbf/cases/upstream_regressions/pocket-floor-hole/model.py:6: MitCAD model_command: commands[0]: F4 (Hole1) was added but failed: the hole does not cut into any participant body. It stays in the timeline; edit it, or remove it with undo or delete_feature",
  "assertions": [
    "ASSERT FAILED: {'problem': '/__w/test.cad.cbf/test.cad.cbf/cases/upstream_regressions/pocket-floor-hole/model.py:6: MitCAD model_command: commands[0]: F4 (Hole1) was added but failed: the hole does not cut into any participant body. It stays in the timeline; edit it, or remove it with undo or delete_feature', 'exception': 'BackendError', 'stage': 'build', 'cbf_error': True, 'traceback': None, 'seconds': 0.027}"
  ]
}
```
