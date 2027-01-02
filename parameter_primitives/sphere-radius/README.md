# sphere-radius

radius must update geometry and return to its initial value.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/issues/83

```python
from cbf import Parameter, Sphere

radius = Parameter(10)
model = Sphere(r=radius).move(x=12)
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 4188.790204786391,
    "bounds": [
      [
        2,
        -10,
        -10
      ],
      [
        22,
        10,
        10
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
        "volume": 4188.790204786392,
        "bounds": [
          [
            1.999999999999993,
            -10.000000000000004,
            -10.000000000000002
          ],
          [
            22.0,
            10.000000000000004,
            10.0
          ]
        ]
      }
    ],
    "volume": 4188.790204786392,
    "bounds": [
      [
        1.999999999999993,
        -10.000000000000004,
        -10.000000000000002
      ],
      [
        22.0,
        10.000000000000004,
        10.0
      ]
    ]
  },
  "step_volume": 4188.790204786388,
  "step_fixed_volume": 4188.790204786392,
  "step_integration_error": 8.526512829121208e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 4188.790204786392 / 4188.790 | PASS |
| radius = 14 mm · [picture](solidcraft/edit-01.png) | 11494.040321933857 / 11494.040 | PASS |
| radius = 7 mm · [picture](solidcraft/edit-02.png) | 1436.755040241732 / 1436.755 | PASS |
| radius = 10 mm · [picture](solidcraft/edit-03.png) | 4188.790204786392 / 4188.790 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 4188.790204786391,
    "bounds": [
      [
        2,
        -10,
        -10
      ],
      [
        22,
        10,
        10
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
        "volume": 4188.790204786393,
        "bounds": [
          [
            2.0,
            -10.0,
            -10.0
          ],
          [
            22.0,
            10.0,
            10.0
          ]
        ]
      }
    ],
    "volume": 4188.790204786393,
    "bounds": [
      [
        2.0,
        -10.0,
        -10.0
      ],
      [
        22.0,
        10.0,
        10.0
      ]
    ]
  },
  "step_volume": 4188.790204786388,
  "step_fixed_volume": 4188.790204786392,
  "step_integration_error": 8.526512829121208e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 4188.790204786393 / 4188.790 | PASS |
| radius = 14 mm · [picture](mitcad/edit-01.png) | 11494.040321933857 / 11494.040 | PASS |
| radius = 7 mm · [picture](mitcad/edit-02.png) | 1436.7550402417319 / 1436.755 | PASS |
| radius = 10 mm · [picture](mitcad/edit-03.png) | 4188.790204786393 / 4188.790 | PASS |

All local probe coordinates and expected values are in result.json.
