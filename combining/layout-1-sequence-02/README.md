# layout-1-sequence-02

Check the material of (a + b) - c at each x cell, including gaps.

Source: New extended case

```python
from cbf import Box

a = Box(40, 20, 10).move(x=0)
b = Box(20, 20, 10).move(x=15)
c = Box(25, 20, 10).move(x=-2.5)
d = Box(5, 20, 10).move(x=14.5)
model = (a + b) - c
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 4000,
    "bounds": [
      [
        -20,
        -10,
        -5
      ],
      [
        25,
        10,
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
        "volume": 3000.0,
        "bounds": [
          [
            10.0,
            -10.0,
            -5.0
          ],
          [
            25.0,
            10.0,
            5.0
          ]
        ]
      },
      {
        "volume": 1000.0,
        "bounds": [
          [
            -20.0,
            -10.0,
            -5.0
          ],
          [
            -15.0,
            10.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 4000.0,
    "bounds": [
      [
        -20.0,
        -10.0,
        -5.0
      ],
      [
        25.0,
        10.0,
        5.0
      ]
    ]
  },
  "step_volume": 4000.0,
  "step_fixed_volume": 4000.0,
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
    "volume": 4000,
    "bounds": [
      [
        -20,
        -10,
        -5
      ],
      [
        25,
        10,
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
        "volume": 999.9999999999999,
        "bounds": [
          [
            -20.0,
            -10.0,
            -5.0
          ],
          [
            -15.0,
            10.0,
            5.0
          ]
        ]
      },
      {
        "volume": 3000.0,
        "bounds": [
          [
            10.0,
            -10.0,
            -5.0
          ],
          [
            25.0,
            10.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 4000.0,
    "bounds": [
      [
        -20.0,
        -10.0,
        -5.0
      ],
      [
        25.0,
        10.0,
        5.0
      ]
    ]
  },
  "step_volume": 4000.0000000000005,
  "step_fixed_volume": 4000.0,
  "step_integration_error": 2.1316282072803e-16,
  "problem": null,
  "assertions": []
}
```
