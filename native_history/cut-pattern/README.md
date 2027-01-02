# cut-pattern

Check material and inspect whether the translator repeats operations or bodies.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/issues/60

```python
from cbf import Box, Cylinder, Linear

plate = Box(100, 40, 10)
hole = Cylinder(d=6, h=20).move(x=-30)
model = plate - hole.pattern(Linear(4, x=20))
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 38869.02664470767,
    "bounds": [
      [
        -50,
        -20,
        -5
      ],
      [
        50,
        20,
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
        "volume": 38869.02664470766,
        "bounds": [
          [
            -50.0,
            -20.0,
            -5.0
          ],
          [
            50.0,
            20.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 38869.02664470766,
    "bounds": [
      [
        -50.0,
        -20.0,
        -5.0
      ],
      [
        50.0,
        20.0,
        5.0
      ]
    ]
  },
  "step_volume": 38869.02664470769,
  "step_fixed_volume": 38869.02664470768,
  "step_integration_error": 3.769546289141936e-16,
  "problem": null,
  "assertions": []
}
```

Native command plan (proposal, not accepted):
```json
{
  "target": "feature_pattern",
  "status": "matches_proposal",
  "expected_matches": 1,
  "matches": [
    "solid.pattern.rectangular"
  ],
  "commands": [
    {
      "command": "solid.cylinder",
      "type": "solid.cylinder",
      "targets_features": false,
      "params": {
        "diameter": 6.0,
        "height": 20.0,
        "base": [
          -30.0,
          0.0,
          -10.0
        ],
        "axis": [
          0.0,
          0.0,
          1.0
        ],
        "operation": "cut",
        "targets": [
          "Body1"
        ],
        "name": "Cut 1"
      }
    },
    {
      "command": "solid.pattern.rectangular",
      "type": "solid.pattern.rectangular",
      "targets_features": true,
      "params": {
        "dir1": [
          20.0,
          0.0,
          0.0
        ],
        "count1": 4,
        "spacing1": 20.0,
        "features": [
          "Cut 1"
        ],
        "participants": [
          "Body1"
        ],
        "name": "Pattern 1"
      }
    }
  ]
}
```

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 38869.02664470767,
    "bounds": [
      [
        -50,
        -20,
        -5
      ],
      [
        50,
        20,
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
        "volume": 38869.02664470768,
        "bounds": [
          [
            -50.0,
            -20.0,
            -5.0
          ],
          [
            50.0,
            20.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 38869.02664470768,
    "bounds": [
      [
        -50.0,
        -20.0,
        -5.0
      ],
      [
        50.0,
        20.0,
        5.0
      ]
    ]
  },
  "step_volume": 38869.02664470769,
  "step_fixed_volume": 38869.02664470765,
  "step_integration_error": 3.769546289141953e-16,
  "problem": null,
  "assertions": []
}
```

Native command plan (proposal, not accepted):
```json
{
  "target": "feature_pattern",
  "status": "matches_proposal",
  "expected_matches": 1,
  "matches": [
    "rectangular_pattern"
  ],
  "commands": [
    {
      "command": "add_feature",
      "type": "cylinder",
      "targets_features": false,
      "params": {
        "uid": "F2",
        "def": {
          "type": "cylinder",
          "plane": {
            "origin": [
              -30.0,
              0.0,
              -10.0
            ],
            "normal": [
              0.0,
              0.0,
              1.0
            ],
            "x_axis": [
              1.0,
              0.0,
              0.0
            ]
          },
          "center": [
            0.0,
            0.0
          ],
          "diameter": 6.0,
          "height": 20.0,
          "symmetric": false,
          "operation": "cut",
          "participants": [
            "F1.b0"
          ]
        }
      }
    },
    {
      "command": "add_feature",
      "type": "rectangular_pattern",
      "targets_features": true,
      "params": {
        "uid": "F3",
        "def": {
          "type": "rectangular_pattern",
          "distance_type": "spacing",
          "objects": {
            "type": "features",
            "features": [
              "F2"
            ]
          },
          "compute": "identical",
          "direction1": {
            "axis": {
              "origin": [
                0.0,
                0.0,
                0.0
              ],
              "direction": [
                20.0,
                0.0,
                0.0
              ]
            },
            "quantity": 4,
            "distance": 20.0
          }
        }
      }
    }
  ]
}
```
