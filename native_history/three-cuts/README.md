# three-cuts

Check material and inspect whether the translator repeats operations or bodies.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/issues/82

```python
from cbf import Box, Cylinder

plate = Box(100, 40, 10)
left = Cylinder(d=6, h=20).move(x=-30)
middle = Cylinder(d=6, h=20)
right = Cylinder(d=6, h=20).move(x=30)
model = plate - left - middle - right
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 39151.76998353076,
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
        "volume": 39151.76998353075,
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
    "volume": 39151.76998353075,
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
  "step_volume": 39151.76998353077,
  "step_fixed_volume": 39151.76998353076,
  "step_integration_error": 3.7695462891419597e-16,
  "problem": null,
  "assertions": []
}
```

Native command plan (proposal, not accepted):
```json
{
  "target": "direct_cuts",
  "status": "matches_proposal",
  "expected_matches": 3,
  "matches": [
    "solid.cylinder",
    "solid.cylinder",
    "solid.cylinder"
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
        ]
      }
    },
    {
      "command": "solid.cylinder",
      "type": "solid.cylinder",
      "targets_features": false,
      "params": {
        "diameter": 6.0,
        "height": 20.0,
        "base": [
          0.0,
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
        ]
      }
    },
    {
      "command": "solid.cylinder",
      "type": "solid.cylinder",
      "targets_features": false,
      "params": {
        "diameter": 6.0,
        "height": 20.0,
        "base": [
          30.0,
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
        ]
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
    "volume": 39151.76998353076,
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
        "volume": 39151.76998353077,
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
    "volume": 39151.76998353077,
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
  "step_volume": 39151.76998353077,
  "step_fixed_volume": 39151.769983530736,
  "step_integration_error": 3.769546289141952e-16,
  "problem": null,
  "assertions": []
}
```

Native command plan (proposal, not accepted):
```json
{
  "target": "direct_cuts",
  "status": "matches_proposal",
  "expected_matches": 3,
  "matches": [
    "cylinder",
    "cylinder",
    "cylinder"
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
      "type": "cylinder",
      "targets_features": false,
      "params": {
        "uid": "F3",
        "def": {
          "type": "cylinder",
          "plane": {
            "origin": [
              0.0,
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
      "type": "cylinder",
      "targets_features": false,
      "params": {
        "uid": "F4",
        "def": {
          "type": "cylinder",
          "plane": {
            "origin": [
              30.0,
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
    }
  ]
}
```
