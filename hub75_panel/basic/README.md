# basic

Original fixed upright clearance envelope.

Source: https://github.com/brainboxemb/catalog.cad.cbpf/tree/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/components/hub75_panel/

```python
"""Original fixed Basic envelope in the upright cabinet frame."""
from cbf import Anchor, Box, Component

with Component("Hub75Panel",color="#242B32") as panel:
    Box(159.7,319.71,14.5,anchor=Anchor.BOTTOM)

model = panel.rotate(x=90).at(y=7.25,z=159.855)
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 740336.4615,
    "bounds": [
      [
        -79.85,
        -7.25,
        0
      ],
      [
        79.85,
        7.25,
        319.71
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
        "volume": 740336.4615,
        "bounds": [
          [
            -79.85,
            -7.25,
            0.0
          ],
          [
            79.85,
            7.25,
            319.71
          ]
        ]
      }
    ],
    "volume": 740336.4615,
    "bounds": [
      [
        -79.85,
        -7.25,
        0.0
      ],
      [
        79.85,
        7.25,
        319.71
      ]
    ]
  },
  "step_volume": 740336.4614999999,
  "step_fixed_volume": 740336.4614999999,
  "step_integration_error": 2.137569690784297e-16,
  "problem": null,
  "assertions": []
}
```

### Native save and reopen

```json
[
  {
    "state": "nominal-reopened",
    "file": "nominal-reopened.sc",
    "bytes": 14109,
    "measured": {
      "solids": 1,
      "parts": [
        {
          "volume": 740336.4615,
          "bounds": [
            [
              -79.85,
              -7.25,
              0.0
            ],
            [
              79.85,
              7.25,
              319.71
            ]
          ]
        }
      ],
      "volume": 740336.4615,
      "bounds": [
        [
          -79.85,
          -7.25,
          0.0
        ],
        [
          79.85,
          7.25,
          319.71
        ]
      ]
    },
    "step_volume": 740336.4614999999,
    "step_fixed_volume": 740336.4614999999,
    "step_integration_error": 2.137569690784297e-16,
    "step_solids": 1,
    "points": [
      {
        "point": [
          0,
          0,
          159.855
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          79.8,
          0,
          159
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          79.9,
          0,
          159
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          0,
          7.2,
          159
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0,
          7.3,
          159
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          0,
          0,
          319.8
        ],
        "expected": false,
        "actual": false
      }
    ],
    "errors": [],
    "native_structure": {
      "format": "solidcraft/107",
      "root_id": 0,
      "components": [
        {
          "id": 1,
          "name": "Hub75Panel"
        }
      ],
      "occurrences": [
        {
          "id": 2,
          "component": 1,
          "parent": 0,
          "transform": [
            [
              1.0,
              0.0,
              0.0,
              0.0
            ],
            [
              0.0,
              0.0,
              -1.0,
              7.25
            ],
            [
              0.0,
              1.0,
              0.0,
              159.855
            ]
          ]
        }
      ],
      "parameters": [],
      "features": [
        {
          "id": 3,
          "component": 1,
          "type": "box"
        }
      ]
    }
  }
]
```

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 740336.4615,
    "bounds": [
      [
        -79.85,
        -7.25,
        0
      ],
      [
        79.85,
        7.25,
        319.71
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
        "volume": 740336.4615,
        "bounds": [
          [
            -79.85,
            -7.25,
            0.0
          ],
          [
            79.85,
            7.25,
            319.71
          ]
        ]
      }
    ],
    "volume": 740336.4615,
    "bounds": [
      [
        -79.85,
        -7.25,
        0.0
      ],
      [
        79.85,
        7.25,
        319.71
      ]
    ]
  },
  "step_volume": 740336.4614999999,
  "step_fixed_volume": 740336.4614999999,
  "step_integration_error": 1.472850012587602e-16,
  "problem": null,
  "assertions": []
}
```

### Native save and reopen

```json
[
  {
    "state": "nominal-reopened",
    "file": "nominal-reopened.mitcad",
    "bytes": 2293,
    "measured": {
      "solids": 1,
      "parts": [
        {
          "volume": 740336.4615,
          "bounds": [
            [
              -79.85,
              -7.25,
              0.0
            ],
            [
              79.85,
              7.25,
              319.71
            ]
          ]
        }
      ],
      "volume": 740336.4615,
      "bounds": [
        [
          -79.85,
          -7.25,
          0.0
        ],
        [
          79.85,
          7.25,
          319.71
        ]
      ]
    },
    "step_volume": 740336.4614999999,
    "step_fixed_volume": 740336.4614999999,
    "step_integration_error": 1.472850012587602e-16,
    "step_solids": 1,
    "points": [
      {
        "point": [
          0,
          0,
          159.855
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          79.8,
          0,
          159
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          79.9,
          0,
          159
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          0,
          7.2,
          159
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0,
          7.3,
          159
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          0,
          0,
          319.8
        ],
        "expected": false,
        "actual": false
      }
    ],
    "errors": [],
    "native_structure": {
      "format": "mitcad",
      "root_id": "C0",
      "components": [
        {
          "id": "C2",
          "name": "Hub75Panel"
        }
      ],
      "occurrences": [
        {
          "id": "O2",
          "component": "C2",
          "parent": "C0",
          "transform": [
            [
              1.0,
              0.0,
              0.0,
              0.0
            ],
            [
              0.0,
              0.0,
              -1.0,
              7.25
            ],
            [
              0.0,
              1.0,
              0.0,
              159.855
            ]
          ]
        }
      ],
      "parameters": [],
      "features": [
        {
          "id": "F1",
          "component": "C2",
          "type": "box"
        }
      ]
    }
  }
]
```
