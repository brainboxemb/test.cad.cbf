# layout-2-sequence-02

Check every rectangular material cell for (a + b) - c.

Source: New extended case

```python
from cbf import Box

a = Box(40, 30, 10).move(x=0, y=0, z=0)
b = Box(10, 44, 20).move(x=0, y=0, z=0)
c = Box(27, 10, 24).move(x=1.5, y=2, z=0)
d = Box(36, 20, 10).move(x=0, y=0, z=3)
model = (a + b) - c
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 14100,
    "bounds": [
      [
        -20,
        -22,
        -10
      ],
      [
        20,
        22,
        10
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
        "volume": 14100.0,
        "bounds": [
          [
            -20.0,
            -22.0,
            -10.0
          ],
          [
            20.0,
            22.0,
            10.0
          ]
        ]
      }
    ],
    "volume": 14100.0,
    "bounds": [
      [
        -20.0,
        -22.0,
        -10.0
      ],
      [
        20.0,
        22.0,
        10.0
      ]
    ]
  },
  "step_volume": 14100.000000000004,
  "step_fixed_volume": 14100.000000000002,
  "step_integration_error": 3.1232647725718687e-16,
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
    "volume": 14100,
    "bounds": [
      [
        -20,
        -22,
        -10
      ],
      [
        20,
        22,
        10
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
        "volume": 14100.000000000002,
        "bounds": [
          [
            -20.0,
            -22.0,
            -10.0
          ],
          [
            20.0,
            22.0,
            10.0
          ]
        ]
      }
    ],
    "volume": 14100.000000000002,
    "bounds": [
      [
        -20.0,
        -22.0,
        -10.0
      ],
      [
        20.0,
        22.0,
        10.0
      ]
    ]
  },
  "step_volume": 14100.000000000004,
  "step_fixed_volume": 14100.0,
  "step_integration_error": 2.1586108428154951e-16,
  "problem": null,
  "assertions": []
}
```
