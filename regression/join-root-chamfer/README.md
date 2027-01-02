# join-root-chamfer

Add material at the selected concave root, not the opposite edge.

Source: CBPF tests/integration/forge/test_boolean_join_edges_native.py

```python
from cbf import Box, Edges

base = Box(20, 20, 10)
lip = Box(10, 10, 10).move(x=10, z=10)
model = (base + lip).chamfer(1, Edges.between(base.top, lip.left))
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 5005.0,
    "bounds": [
      [
        -10,
        -10,
        -5
      ],
      [
        15,
        10,
        15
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
        "volume": 5005.0,
        "bounds": [
          [
            -10.0,
            -10.0,
            -5.0
          ],
          [
            15.0,
            10.0,
            15.0
          ]
        ]
      }
    ],
    "volume": 5005.0,
    "bounds": [
      [
        -10.0,
        -10.0,
        -5.0
      ],
      [
        15.0,
        10.0,
        15.0
      ]
    ]
  },
  "step_volume": 5005.000000000001,
  "step_fixed_volume": 5005.0,
  "step_integration_error": 4.049048678044692e-16,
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
    "volume": 5005.0,
    "bounds": [
      [
        -10,
        -10,
        -5
      ],
      [
        15,
        10,
        15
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
        "volume": 5005.0,
        "bounds": [
          [
            -10.0,
            -10.0,
            -5.0
          ],
          [
            15.0,
            10.0,
            15.0
          ]
        ]
      }
    ],
    "volume": 5005.0,
    "bounds": [
      [
        -10.0,
        -10.0,
        -5.0
      ],
      [
        15.0,
        10.0,
        15.0
      ]
    ]
  },
  "step_volume": 5005.0,
  "step_fixed_volume": 5004.999999999999,
  "step_integration_error": 3.4416913763379883e-16,
  "problem": null,
  "assertions": []
}
```
