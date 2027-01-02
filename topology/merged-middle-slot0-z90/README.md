# merged-middle-slot0-z90

All surviving pieces of the merged top must be selected.

Source: New extended case

```python
from cbf import Box, Edges

left = Box(20, 20, 10).move(x=-20)
middle = Box(20, 20, 10)
right = Box(20, 20, 10).move(x=20)
part = (left + middle) + right
part = part.rotate(z=90)
model = part.chamfer(0.5, Edges.around(middle.top))
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 11980.166666666666,
    "bounds": [
      [
        -30,
        -10,
        -5
      ],
      [
        -10,
        50,
        5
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
        "volume": 11980.166666666668,
        "bounds": [
          [
            -30.0,
            -10.000000000000004,
            -5.0
          ],
          [
            -9.999999999999998,
            50.0,
            5.000000000000001
          ]
        ]
      }
    ],
    "volume": 11980.166666666668,
    "bounds": [
      [
        -30.0,
        -10.000000000000004,
        -5.0
      ],
      [
        -9.999999999999998,
        50.0,
        5.000000000000001
      ]
    ]
  },
  "step_volume": 11980.166666666666,
  "step_fixed_volume": 11980.166666666664,
  "step_integration_error": 3.505967446184705e-16,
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
    "volume": 11980.166666666666,
    "bounds": [
      [
        -30,
        -10,
        -5
      ],
      [
        -10,
        50,
        5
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
        "volume": 11980.166666666664,
        "bounds": [
          [
            -30.0,
            -10.0,
            -5.0
          ],
          [
            -9.999999999999996,
            50.0,
            5.000000000000001
          ]
        ]
      }
    ],
    "volume": 11980.166666666664,
    "bounds": [
      [
        -30.0,
        -10.0,
        -5.0
      ],
      [
        -9.999999999999996,
        50.0,
        5.000000000000001
      ]
    ]
  },
  "step_volume": 11980.166666666706,
  "step_fixed_volume": 11980.166666666706,
  "step_integration_error": 3.505967446184705e-16,
  "problem": null,
  "assertions": []
}
```
