# middle-t1-holes2

Open all of the merged top and drill exactly the requested holes through the floor.

Source: CBF SHELL-02 extended to three faces and subsequent pattern cut

```python
from cbf import Box, Cylinder, Linear

left = Box(20, 20, 10).move(x=-20)
middle = Box(20, 20, 10)
right = Box(20, 20, 10).move(x=20)
tray = ((left + middle) + right).shell(1, open=middle.top)
seed = Cylinder(d=4, h=20).move(x=-20)
model = tray - seed.pattern(Linear(2, x=20))
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 2578.8672587712817,
    "bounds": [
      [
        -30,
        -10,
        -5
      ],
      [
        30,
        10,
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
        "volume": 2578.86725877128,
        "bounds": [
          [
            -30.0,
            -10.0,
            -5.0
          ],
          [
            30.0,
            10.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 2578.86725877128,
    "bounds": [
      [
        -30.0,
        -10.0,
        -5.0
      ],
      [
        30.0,
        10.0,
        5.0
      ]
    ]
  },
  "step_volume": 2578.8672587712826,
  "step_fixed_volume": 2578.86725877128,
  "step_integration_error": 1.390400764982651e-15,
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
    "volume": 2578.8672587712817,
    "bounds": [
      [
        -30,
        -10,
        -5
      ],
      [
        30,
        10,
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
        "volume": 2578.8672587712836,
        "bounds": [
          [
            -30.0,
            -10.0,
            -5.0
          ],
          [
            30.0,
            10.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 2578.8672587712836,
    "bounds": [
      [
        -30.0,
        -10.0,
        -5.0
      ],
      [
        30.0,
        10.0,
        5.0
      ]
    ]
  },
  "step_volume": 2578.8672587712836,
  "step_fixed_volume": 2578.8672587712854,
  "step_integration_error": 9.588970792983808e-16,
  "problem": null,
  "assertions": []
}
```
