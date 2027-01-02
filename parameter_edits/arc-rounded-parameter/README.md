# arc-rounded-parameter

Round a line-to-arc corner; compare sketch and solid fillet strategies.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/issues/59

```python
from cbf import Outline, Parameter, Plane, Sketch

size = Parameter(40)
with Sketch(Plane.XY) as drawing:
    (
        Outline(0, 0)
        .line_to(size, 0)
        .arc_to(size, 20, through=(size + 4, 10), radius=3)
        .line_to(0, 20)
        .close()
    )

model = drawing.extrude(5)
```

## solidcraft: DOCUMENTED / OPEN

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

Finding: [QF-003](../../findings.md) · documented · raw result: failed

```json
{
  "expected": {
    "volume": 4273.637749400913,
    "bounds": [
      [
        0,
        0,
        0
      ],
      [
        44,
        20,
        5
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
  "problem": "/__w/test.cad.cbf/test.cad.cbf/cases/parameter_edits/arc-rounded-parameter/model.py:6: SolidCraft sketch.fillet: call_command: invalid parameters for `sketch.fillet`: the curves must share a corner point",
  "assertions": [
    "ASSERT FAILED: {'problem': '/__w/test.cad.cbf/test.cad.cbf/cases/parameter_edits/arc-rounded-parameter/model.py:6: SolidCraft sketch.fillet: call_command: invalid parameters for `sketch.fillet`: the curves must share a corner point', 'exception': 'BackendError', 'stage': 'build', 'cbf_error': True, 'traceback': None, 'seconds': 0.013}"
  ]
}
```

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 4273.637749400913,
    "bounds": [
      [
        0,
        0,
        0
      ],
      [
        44,
        20,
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
        "volume": 4273.637749400914,
        "bounds": [
          [
            0.0,
            -1.7763568394002505e-15,
            0.0
          ],
          [
            44.0,
            20.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 4273.637749400914,
    "bounds": [
      [
        0.0,
        -1.7763568394002505e-15,
        0.0
      ],
      [
        44.0,
        20.0,
        5.0
      ]
    ]
  },
  "step_volume": 4273.637749400972,
  "step_fixed_volume": 4273.637749400972,
  "step_integration_error": 1.821993924383951e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 4273.637749400914 / 4273.638 | PASS |
| size = 25 mm · [picture](mitcad/edit-01.png) | 2773.637749400915 / 2773.638 | PASS |
| size = 55 mm · [picture](mitcad/edit-02.png) | 5773.637749400913 / 5773.638 | PASS |
| size = 40 mm · [picture](mitcad/edit-03.png) | 4273.637749400914 / 4273.638 | PASS |

All local probe coordinates and expected values are in result.json.
