# layout-2-sequence-15

Check every rectangular material cell for (a + b) & (c + d).

Source: New extended case

```python
from cbf import Box

a = Box(40, 30, 10).move(x=0, y=0, z=0)
b = Box(10, 44, 20).move(x=0, y=0, z=0)
c = Box(27, 10, 24).move(x=1.5, y=2, z=0)
d = Box(36, 20, 10).move(x=0, y=0, z=3)
model = (a + b) & (c + d)
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 7150,
    "bounds": [
      [
        -18,
        -10,
        -10
      ],
      [
        18,
        10,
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
        "volume": 7150.0,
        "bounds": [
          [
            -18.0,
            -10.0,
            -10.0
          ],
          [
            18.0,
            10.0,
            10.0
          ]
        ]
      }
    ],
    "volume": 7150.0,
    "bounds": [
      [
        -18.0,
        -10.0,
        -10.0
      ],
      [
        18.0,
        10.0,
        10.0
      ]
    ]
  },
  "step_volume": 7149.999999999999,
  "step_fixed_volume": 7149.999999999999,
  "step_integration_error": 3.612929164881865e-16,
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
    "volume": 7150,
    "bounds": [
      [
        -18,
        -10,
        -10
      ],
      [
        18,
        10,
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
        "volume": 7149.999999999999,
        "bounds": [
          [
            -18.0,
            -10.0,
            -10.0
          ],
          [
            18.0,
            10.0,
            10.0
          ]
        ]
      }
    ],
    "volume": 7149.999999999999,
    "bounds": [
      [
        -18.0,
        -10.0,
        -10.0
      ],
      [
        18.0,
        10.0,
        10.0
      ]
    ]
  },
  "step_volume": 7149.999999999998,
  "step_fixed_volume": 7149.999999999999,
  "step_integration_error": 2.6151382041334106e-16,
  "problem": null,
  "assertions": []
}
```
