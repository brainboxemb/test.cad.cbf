# scale-after-hole

Keep the moved bottom anchor and verify hole geometry after scaling.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/blob/912e46662046f0413c5a951251a4fc89e9fc38a9/api/solid/operations/scale.yml

```python
"""The same scaling after drilling must also scale the hole."""
from cbf import Anchor, Box

stock = Box(20, 12, 8, anchor=Anchor.BOTTOM).at(x=7, y=-3, z=2)
drilled = stock.hole(stock.top, d=3, at=(4, 0))
model = drilled.scale(x=1.5, y=0.5, z=2)
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 2795.1769983530758,
    "bounds": [
      [
        -8,
        -6,
        2
      ],
      [
        22,
        0,
        18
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
        "volume": 2795.176998353076,
        "bounds": [
          [
            -8.0,
            -6.0,
            2.0
          ],
          [
            22.0,
            0.0,
            18.000000000000004
          ]
        ]
      }
    ],
    "volume": 2795.176998353076,
    "bounds": [
      [
        -8.0,
        -6.0,
        2.0
      ],
      [
        22.0,
        0.0,
        18.000000000000004
      ]
    ]
  },
  "step_volume": 2795.1771442345853,
  "step_fixed_volume": 2796.6636012125105,
  "step_integration_error": 2.2878277920369795e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 2795.176998353076 / 2795.177 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 2795.1769983530758,
    "bounds": [
      [
        -8,
        -6,
        2
      ],
      [
        22,
        0,
        18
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
        "volume": 2795.1769983530758,
        "bounds": [
          [
            -8.0000001,
            -6.0000001,
            1.9999999
          ],
          [
            22.0000001,
            1e-07,
            18.000000100000005
          ]
        ]
      }
    ],
    "volume": 2795.1769983530758,
    "bounds": [
      [
        -8.0000001,
        -6.0000001,
        1.9999999
      ],
      [
        22.0000001,
        1e-07,
        18.000000100000005
      ]
    ]
  },
  "step_volume": 2795.1769974843883,
  "step_fixed_volume": 2794.371346603043,
  "step_integration_error": 2.6572386094765778e-11,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 2795.1769983530758 / 2795.177 | PASS |

All local probe coordinates and expected values are in result.json.
