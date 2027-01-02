# through-pattern

Check material and inspect whether the translator repeats operations or bodies.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/issues/60

```python
from cbf import Box, Circle, Linear, Sketch

plate = Box(100, 40, 10)
with Sketch(plate.top) as drill:
    Circle(d=6).at(x=-30)

model = plate - drill.extrude(through_all=True).pattern(Linear(4, x=20))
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
            5.000000000000002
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
        5.000000000000002
      ]
    ]
  },
  "step_volume": 38869.02664470769,
  "step_fixed_volume": 38869.02664470768,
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
    "solid.pattern.rectangular"
  ],
  "commands": [
    {
      "command": "solid.extrude",
      "type": "solid.extrude",
      "targets_features": false,
      "params": {
        "through_all": true,
        "through_all2": false,
        "direction": "negative",
        "profiles": "all",
        "operation": "cut",
        "targets": [
          "Body1"
        ],
        "name": "Opening 1"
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
          "Opening 1"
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
  "step_fixed_volume": 38869.026644707694,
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
      "type": "extrude",
      "targets_features": false,
      "params": {
        "uid": "F3",
        "def": {
          "type": "extrude",
          "extent": {
            "type": "through_all",
            "both_sides": false
          },
          "flip": true,
          "profiles": "all",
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
        "uid": "F4",
        "def": {
          "type": "rectangular_pattern",
          "distance_type": "spacing",
          "objects": {
            "type": "features",
            "features": [
              "F3"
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
