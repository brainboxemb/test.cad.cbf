# scale-before-hole

Keep the moved bottom anchor and verify hole geometry after scaling.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/blob/912e46662046f0413c5a951251a4fc89e9fc38a9/api/solid/operations/scale.yml

```python
"""Scale about a moved bottom anchor, then drill an unscaled native hole."""
from cbf import Anchor, Box

stock = Box(20, 12, 8, anchor=Anchor.BOTTOM).at(x=7, y=-3, z=2)
stock = stock.scale(x=1.5, y=0.5, z=2)
model = stock.hole(stock.top, d=3, at=(4, 0))
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 2766.9026644707674,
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
        "volume": 2766.9026644707674,
        "bounds": [
          [
            -8.0,
            -6.0,
            2.0
          ],
          [
            22.0,
            0.0,
            18.0
          ]
        ]
      }
    ],
    "volume": 2766.9026644707674,
    "bounds": [
      [
        -8.0,
        -6.0,
        2.0
      ],
      [
        22.0,
        0.0,
        18.0
      ]
    ]
  },
  "step_volume": 2766.9026644707683,
  "step_fixed_volume": 2766.9026644707674,
  "step_integration_error": 3.7695462891419513e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 2766.9026644707674 / 2766.903 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 2766.9026644707674,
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
        "volume": 2766.902664470768,
        "bounds": [
          [
            -8.0,
            -6.0,
            2.0
          ],
          [
            22.0,
            0.0,
            18.0
          ]
        ]
      }
    ],
    "volume": 2766.902664470768,
    "bounds": [
      [
        -8.0,
        -6.0,
        2.0
      ],
      [
        22.0,
        0.0,
        18.0
      ]
    ]
  },
  "step_volume": 2766.9026644707674,
  "step_fixed_volume": 2766.9026644707633,
  "step_integration_error": 3.700743415417187e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 2766.902664470768 / 2766.903 | PASS |

All local probe coordinates and expected values are in result.json.
