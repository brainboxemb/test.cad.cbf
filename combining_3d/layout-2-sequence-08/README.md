# layout-2-sequence-08

Check every rectangular material cell for (a & b) - c.

Source: New extended case

```python
from cbf import Box

a = Box(40, 30, 10).move(x=0, y=0, z=0)
b = Box(10, 44, 20).move(x=0, y=0, z=0)
c = Box(27, 10, 24).move(x=1.5, y=2, z=0)
d = Box(36, 20, 10).move(x=0, y=0, z=3)
model = (a & b) - c
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 2000,
    "bounds": [
      [
        -5,
        -15,
        -5
      ],
      [
        5,
        15,
        5
      ]
    ],
    "solids": null,
    "error": null,
    "parts": []
  },
  "measured": {
    "solids": 2,
    "parts": [
      {
        "volume": 1200.0000000000002,
        "bounds": [
          [
            -5.0,
            -15.0,
            -5.0
          ],
          [
            5.0,
            -2.9999999999999964,
            5.0
          ]
        ]
      },
      {
        "volume": 800.0,
        "bounds": [
          [
            -5.0,
            6.999999999999998,
            -5.0
          ],
          [
            5.0,
            15.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 2000.0000000000002,
    "bounds": [
      [
        -5.0,
        -15.0,
        -5.0
      ],
      [
        5.0,
        15.0,
        5.0
      ]
    ]
  },
  "step_volume": 2000.0000000000005,
  "step_fixed_volume": 1999.9999999999995,
  "step_integration_error": 2.1316282072803017e-16,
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
    "volume": 2000,
    "bounds": [
      [
        -5,
        -15,
        -5
      ],
      [
        5,
        15,
        5
      ]
    ],
    "solids": null,
    "error": null,
    "parts": []
  },
  "measured": {
    "solids": 2,
    "parts": [
      {
        "volume": 1200.0,
        "bounds": [
          [
            -5.0,
            -15.0,
            -5.0
          ],
          [
            5.0,
            -3.0,
            5.0
          ]
        ]
      },
      {
        "volume": 800.0000000000001,
        "bounds": [
          [
            -5.0,
            7.0,
            -5.0
          ],
          [
            5.0,
            15.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 2000.0,
    "bounds": [
      [
        -5.0,
        -15.0,
        -5.0
      ],
      [
        5.0,
        15.0,
        5.0
      ]
    ]
  },
  "step_volume": 2000.0000000000005,
  "step_fixed_volume": 1999.9999999999995,
  "step_integration_error": 2.1316282072803e-16,
  "problem": null,
  "assertions": []
}
```
