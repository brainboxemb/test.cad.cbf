# layout-3-sequence-07

Check the material of (a & b) + c at each x cell, including gaps.

Source: New extended case

```python
from cbf import Box

a = Box(40, 20, 10).move(x=0)
b = Box(28, 20, 10).move(x=-10)
c = Box(23, 20, 10).move(x=4.5)
d = Box(14, 20, 10).move(x=17)
model = (a & b) + c
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 7200,
    "bounds": [
      [
        -20,
        -10,
        -5
      ],
      [
        16,
        10,
        5
      ]
    ],
    "solids": null,
    "error": null,
    "parts": []
  },
  "measured": {
    "solids": 1,
    "parts": [
      {
        "volume": 7200.0,
        "bounds": [
          [
            -20.0,
            -10.0,
            -5.0
          ],
          [
            16.0,
            10.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 7200.0,
    "bounds": [
      [
        -20.0,
        -10.0,
        -5.0
      ],
      [
        16.0,
        10.0,
        5.0
      ]
    ]
  },
  "step_volume": 7200.0,
  "step_fixed_volume": 7200.0,
  "step_integration_error": 2.368475785867001e-16,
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
    "volume": 7200,
    "bounds": [
      [
        -20,
        -10,
        -5
      ],
      [
        16,
        10,
        5
      ]
    ],
    "solids": null,
    "error": null,
    "parts": []
  },
  "measured": {
    "solids": 1,
    "parts": [
      {
        "volume": 7200.0,
        "bounds": [
          [
            -20.0,
            -10.0,
            -5.0
          ],
          [
            16.0,
            10.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 7200.0,
    "bounds": [
      [
        -20.0,
        -10.0,
        -5.0
      ],
      [
        16.0,
        10.0,
        5.0
      ]
    ]
  },
  "step_volume": 7200.0,
  "step_fixed_volume": 7200.0,
  "step_integration_error": 2.368475785867001e-16,
  "problem": null,
  "assertions": []
}
```
