# composed-blind-3

Every copy has a tapered floor and uncut stock below.

Source: CBPF tests/integration/forge/test_composed_cut_pattern_native.py

```python
from cbf import Box, Cylinder, Cone, Linear

plate = Box(80, 40, 10)
straight = Cylinder(d=3, h=2.5).move(x=-24, z=4.75)
tip = Cone(d=2, top_d=3, h=0.5).move(x=-24, z=3.25)
tool = straight + tip
model = plate - tool.pattern(Linear(3, x=16))
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 31960.730091830126,
    "bounds": [
      [
        -40,
        -20,
        -5
      ],
      [
        40,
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
        "volume": 31960.730091830123,
        "bounds": [
          [
            -40.0,
            -20.0,
            -5.0
          ],
          [
            40.0,
            20.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 31960.730091830123,
    "bounds": [
      [
        -40.0,
        -20.0,
        -5.0
      ],
      [
        40.0,
        20.0,
        5.0
      ]
    ]
  },
  "step_volume": 31960.730091830126,
  "step_fixed_volume": 31960.730091830123,
  "step_integration_error": 1.4393547412463505e-15,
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
    "volume": 31960.730091830126,
    "bounds": [
      [
        -40,
        -20,
        -5
      ],
      [
        40,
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
        "volume": 31960.730091830144,
        "bounds": [
          [
            -40.0,
            -20.0,
            -5.0
          ],
          [
            40.0,
            20.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 31960.730091830144,
    "bounds": [
      [
        -40.0,
        -20.0,
        -5.0
      ],
      [
        40.0,
        20.0,
        5.0
      ]
    ]
  },
  "step_volume": 31960.73009183013,
  "step_fixed_volume": 31960.73009183013,
  "step_integration_error": 2.6987901398165466e-15,
  "problem": null,
  "assertions": []
}
```
