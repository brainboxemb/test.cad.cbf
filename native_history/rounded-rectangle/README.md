# rounded-rectangle

Axis-aligned rounded rectangle: check geometry and inspect native rectangle command.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/issues/57

```python
from cbf import Plane, Rectangle, Sketch

with Sketch(Plane.XY) as drawing:
    Rectangle(80, 40, radius=10)

model = drawing.extrude(10)
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 31141.592653589792,
    "bounds": [
      [
        -40.0,
        -20.0,
        0
      ],
      [
        40.0,
        20.0,
        10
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
        "volume": 31141.59265358979,
        "bounds": [
          [
            -40.0,
            -20.0,
            0.0
          ],
          [
            40.0,
            20.0,
            10.0
          ]
        ]
      }
    ],
    "volume": 31141.59265358979,
    "bounds": [
      [
        -40.0,
        -20.0,
        0.0
      ],
      [
        40.0,
        20.0,
        10.0
      ]
    ]
  },
  "step_volume": 31141.592653589796,
  "step_fixed_volume": 31141.592653589792,
  "step_integration_error": 2.1316282072803e-16,
  "problem": null,
  "assertions": []
}
```

Native command plan (proposal, not accepted):
```json
{
  "target": "rounded_rectangle",
  "status": "matches_proposal",
  "expected_matches": 1,
  "matches": [
    "sketch.rectangle.rounded"
  ],
  "commands": [
    {
      "command": "sketch.rectangle.rounded",
      "type": "sketch.rectangle.rounded",
      "targets_features": false,
      "params": {
        "p0": [
          -40.0,
          -20.0
        ],
        "p1": [
          40.0,
          20.0
        ],
        "radius": 10.0
      }
    },
    {
      "command": "solid.extrude",
      "type": "solid.extrude",
      "targets_features": false,
      "params": {
        "distance": 10.0,
        "profiles": "all",
        "operation": "new",
        "body_name": "Body1",
        "touching": "one_body"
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
    "volume": 31141.592653589792,
    "bounds": [
      [
        -40.0,
        -20.0,
        0
      ],
      [
        40.0,
        20.0,
        10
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
        "volume": 31141.592653589792,
        "bounds": [
          [
            -40.0,
            -20.0,
            0.0
          ],
          [
            40.0,
            20.0,
            10.0
          ]
        ]
      }
    ],
    "volume": 31141.592653589792,
    "bounds": [
      [
        -40.0,
        -20.0,
        0.0
      ],
      [
        40.0,
        20.0,
        10.0
      ]
    ]
  },
  "step_volume": 31141.592653589792,
  "step_fixed_volume": 31141.59265359034,
  "step_integration_error": 2.1316282072803e-16,
  "problem": null,
  "assertions": []
}
```

Native command plan (proposal, not accepted):
```json
{
  "target": "rounded_rectangle",
  "status": "not_applicable",
  "expected_matches": null,
  "matches": [],
  "commands": [
    {
      "command": "sketch.fillet",
      "type": "sketch.fillet",
      "targets_features": false,
      "params": {
        "sketch": "F1",
        "points": [
          "p1"
        ],
        "radius": 10.0
      }
    },
    {
      "command": "sketch.fillet",
      "type": "sketch.fillet",
      "targets_features": false,
      "params": {
        "sketch": "F1",
        "points": [
          "p2"
        ],
        "radius": 10.0
      }
    },
    {
      "command": "sketch.fillet",
      "type": "sketch.fillet",
      "targets_features": false,
      "params": {
        "sketch": "F1",
        "points": [
          "p3"
        ],
        "radius": 10.0
      }
    },
    {
      "command": "sketch.fillet",
      "type": "sketch.fillet",
      "targets_features": false,
      "params": {
        "sketch": "F1",
        "points": [
          "p4"
        ],
        "radius": 10.0
      }
    },
    {
      "command": "add_feature",
      "type": "extrude",
      "targets_features": false,
      "params": {
        "uid": "F2",
        "def": {
          "type": "extrude",
          "extent": {
            "type": "distance",
            "distance": 10.0
          },
          "flip": false,
          "profiles": "all",
          "operation": "new_body",
          "participants": []
        }
      }
    }
  ]
}
```
