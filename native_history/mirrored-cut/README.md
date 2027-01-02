# mirrored-cut

Check material and inspect whether the translator repeats operations or bodies.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/issues/82

```python
from cbf import Box, Cylinder, Plane

plate = Box(100, 40, 10)
hole = Cylinder(d=6, h=20).move(x=20)
model = plate - (hole + hole.mirror(Plane.YZ))
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 39434.513322353836,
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
        "volume": 39434.513322353836,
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
    "volume": 39434.513322353836,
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
  "step_volume": 39434.513322353836,
  "step_fixed_volume": 39434.513322353836,
  "step_integration_error": 3.7695462891419444e-16,
  "problem": null,
  "assertions": []
}
```

Native command plan (proposal, not accepted):
```json
{
  "target": "feature_mirror",
  "status": "matches_proposal",
  "expected_matches": 1,
  "matches": [
    "solid.mirror"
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
          20.0,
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
      "command": "solid.mirror",
      "type": "solid.mirror",
      "targets_features": true,
      "params": {
        "plane": {
          "origin": [
            0.0,
            0.0,
            0.0
          ],
          "normal": [
            1.0,
            0.0,
            0.0
          ]
        },
        "features": [
          "Cut 1"
        ],
        "participants": [
          "Body1"
        ],
        "name": "Mirror 1"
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
    "volume": 39434.513322353836,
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
        "volume": 39434.513322353836,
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
    "volume": 39434.513322353836,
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
  "step_volume": 39434.51332235384,
  "step_fixed_volume": 39434.51332235365,
  "step_integration_error": 2.1316282072803e-16,
  "problem": null,
  "assertions": []
}
```

Native command plan (proposal, not accepted):
```json
{
  "target": "feature_mirror",
  "status": "matches_proposal",
  "expected_matches": 1,
  "matches": [
    "mirror"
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
              20.0,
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
      "type": "mirror",
      "targets_features": true,
      "params": {
        "uid": "F3",
        "def": {
          "type": "mirror",
          "objects": {
            "type": "features",
            "features": [
              "F2"
            ]
          },
          "compute": "identical",
          "plane": {
            "origin": [
              0.0,
              0.0,
              0.0
            ],
            "normal": [
              1.0,
              0.0,
              0.0
            ]
          },
          "combine": false
        }
      }
    }
  ]
}
```
