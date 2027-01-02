# layout-1-sequence-02

Check every rectangular material cell for (a + b) - c.

Source: New extended case

```python
from cbf import Box

a = Box(20, 16, 12).move(x=0, y=0, z=0)
b = Box(17, 15, 11).move(x=6.5, y=-4.5, z=2.5)
c = Box(17, 14, 11).move(x=-5.5, y=5, z=-3.5)
d = Box(12, 15, 20).move(x=0, y=3.5, z=0)
model = (a + b) - c
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 4417,
    "bounds": [
      [
        -10,
        -12,
        -6
      ],
      [
        15,
        8,
        8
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
        "volume": 4417.0,
        "bounds": [
          [
            -10.0,
            -12.0,
            -6.0
          ],
          [
            15.0,
            8.0,
            8.0
          ]
        ]
      }
    ],
    "volume": 4417.0,
    "bounds": [
      [
        -10.0,
        -12.0,
        -6.0
      ],
      [
        15.0,
        8.0,
        8.0
      ]
    ]
  },
  "step_volume": 4416.999999999999,
  "step_fixed_volume": 4417.0,
  "step_integration_error": 8.247371040072596e-16,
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
    "volume": 4417,
    "bounds": [
      [
        -10,
        -12,
        -6
      ],
      [
        15,
        8,
        8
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
        "volume": 4417.0,
        "bounds": [
          [
            -10.0,
            -12.0,
            -6.0
          ],
          [
            15.0,
            8.0,
            8.0
          ]
        ]
      }
    ],
    "volume": 4417.0,
    "bounds": [
      [
        -10.0,
        -12.0,
        -6.0
      ],
      [
        15.0,
        8.0,
        8.0
      ]
    ]
  },
  "step_volume": 4417.000000000001,
  "step_fixed_volume": 4417.0,
  "step_integration_error": 3.67765981348957e-16,
  "problem": null,
  "assertions": []
}
```
