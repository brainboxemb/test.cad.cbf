# torus-minor-radius

radius must update geometry and return to its initial value.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/issues/83

```python
from cbf import Parameter, Torus

radius = Parameter(4)
model = Torus(major=20, minor=radius)
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 6316.54681669719,
    "bounds": [
      [
        -24,
        -24,
        -4
      ],
      [
        24,
        24,
        4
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
        "volume": 6316.546816697191,
        "bounds": [
          [
            -24.0,
            -24.0,
            -4.0
          ],
          [
            24.000000000000004,
            24.0,
            4.0
          ]
        ]
      }
    ],
    "volume": 6316.546816697191,
    "bounds": [
      [
        -24.0,
        -24.0,
        -4.0
      ],
      [
        24.000000000000004,
        24.0,
        4.0
      ]
    ]
  },
  "step_volume": 6316.546816697189,
  "step_fixed_volume": 6316.546816697186,
  "step_integration_error": 1.1308638867425837e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 6316.546816697191 / 6316.547 | PASS |
| radius = 6 mm · [picture](solidcraft/edit-01.png) | 14212.230337568679 / 14212.230 | PASS |
| radius = 3 mm · [picture](solidcraft/edit-02.png) | 3553.057584392169 / 3553.058 | PASS |
| radius = 4 mm · [picture](solidcraft/edit-03.png) | 6316.546816697191 / 6316.547 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 6316.54681669719,
    "bounds": [
      [
        -24,
        -24,
        -4
      ],
      [
        24,
        24,
        4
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
        "volume": 6316.546816697188,
        "bounds": [
          [
            -24.0,
            -24.0,
            -4.0
          ],
          [
            24.0,
            24.0,
            4.0
          ]
        ]
      }
    ],
    "volume": 6316.546816697188,
    "bounds": [
      [
        -24.0,
        -24.0,
        -4.0
      ],
      [
        24.0,
        24.0,
        4.0
      ]
    ]
  },
  "step_volume": 6316.546816697193,
  "step_fixed_volume": 6316.546816697437,
  "step_integration_error": 7.916047207198081e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 6316.546816697188 / 6316.547 | PASS |
| radius = 6 mm · [picture](mitcad/edit-01.png) | 14212.230337568677 / 14212.230 | PASS |
| radius = 3 mm · [picture](mitcad/edit-02.png) | 3553.0575843921665 / 3553.058 | PASS |
| radius = 4 mm · [picture](mitcad/edit-03.png) | 6316.546816697188 / 6316.547 | PASS |

All local probe coordinates and expected values are in result.json.
