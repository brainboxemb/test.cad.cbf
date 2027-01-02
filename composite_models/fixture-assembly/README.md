# fixture-assembly

Nested fixture with drilled plates and four linked spacers.

Source: New composite verification model

```python
"""Fixture with two drilled plates and four linked spacer components."""
from cbf import Box, Component, Cylinder, Rectangular, component

@component
class Spacer:
    def build(self):
        return Cylinder(d=12, h=20) - Cylinder(d=5, h=30)

def drilled_plate():
    stock = Box(80, 60, 6)
    hole = Cylinder(d=5, h=20).move(x=-30, y=-20)
    return stock - hole.pattern(Rectangular(2, 2, x=60, y=40))

with Component("Fixture") as model:
    with Component("Lower plate"):
        drilled_plate().move(z=-13)
    with Component("Upper plate"):
        drilled_plate().move(z=13)
    with Component("Spacers"):
        for x in (-30, 30):
            for y in (-20, 20):
                Spacer().at(x=x, y=y)
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 64134.512719466766,
    "bounds": [
      [
        -40,
        -30,
        -16
      ],
      [
        40,
        30,
        16
      ]
    ],
    "solids": 6,
    "error": null,
    "parts": []
  },
  "measured": {
    "solids": 6,
    "parts": [
      {
        "volume": 28328.76110196153,
        "bounds": [
          [
            -40.0,
            -30.0,
            -16.0
          ],
          [
            40.0,
            30.0,
            -10.0
          ]
        ]
      },
      {
        "volume": 28328.76110196153,
        "bounds": [
          [
            -40.0,
            -30.0,
            10.0
          ],
          [
            40.0,
            30.0,
            16.0
          ]
        ]
      },
      {
        "volume": 1869.247628885927,
        "bounds": [
          [
            -36.0,
            -26.0,
            -10.000000000000002
          ],
          [
            -24.0,
            -14.0,
            10.000000000000002
          ]
        ]
      },
      {
        "volume": 1869.247628885927,
        "bounds": [
          [
            -36.0,
            14.0,
            -10.000000000000002
          ],
          [
            -24.0,
            26.0,
            10.000000000000002
          ]
        ]
      },
      {
        "volume": 1869.247628885927,
        "bounds": [
          [
            24.0,
            -26.0,
            -10.000000000000002
          ],
          [
            36.0,
            -14.0,
            10.000000000000002
          ]
        ]
      },
      {
        "volume": 1869.247628885927,
        "bounds": [
          [
            24.0,
            14.0,
            -10.000000000000002
          ],
          [
            36.0,
            26.0,
            10.000000000000002
          ]
        ]
      }
    ],
    "volume": 64134.512719466766,
    "bounds": [
      [
        -40.0,
        -30.0,
        -16.0
      ],
      [
        40.0,
        30.0,
        16.0
      ]
    ]
  },
  "step_volume": 64134.51271946676,
  "step_fixed_volume": 64134.512719466766,
  "step_integration_error": 4.071109992273281e-16,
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
    "volume": 64134.512719466766,
    "bounds": [
      [
        -40,
        -30,
        -16
      ],
      [
        40,
        30,
        16
      ]
    ],
    "solids": 6,
    "error": null,
    "parts": []
  },
  "measured": {
    "solids": 6,
    "parts": [
      {
        "volume": 28328.761101961558,
        "bounds": [
          [
            -40.0,
            -30.0,
            -16.0
          ],
          [
            40.0,
            30.0,
            -10.0
          ]
        ]
      },
      {
        "volume": 28328.761101961558,
        "bounds": [
          [
            -40.0,
            -30.0,
            10.0
          ],
          [
            40.0,
            30.0,
            16.0
          ]
        ]
      },
      {
        "volume": 1869.2476288859275,
        "bounds": [
          [
            -36.0,
            -26.0,
            -10.0
          ],
          [
            -24.0,
            -14.0,
            10.0
          ]
        ]
      },
      {
        "volume": 1869.2476288859275,
        "bounds": [
          [
            -36.0,
            14.0,
            -10.0
          ],
          [
            -24.0,
            26.0,
            10.0
          ]
        ]
      },
      {
        "volume": 1869.2476288859275,
        "bounds": [
          [
            24.0,
            -26.0,
            -10.0
          ],
          [
            36.0,
            -14.0,
            10.0
          ]
        ]
      },
      {
        "volume": 1869.2476288859275,
        "bounds": [
          [
            24.0,
            14.0,
            -10.0
          ],
          [
            36.0,
            26.0,
            10.0
          ]
        ]
      }
    ],
    "volume": 64134.512719466824,
    "bounds": [
      [
        -40.0,
        -30.0,
        -16.0
      ],
      [
        40.0,
        30.0,
        16.0
      ]
    ]
  },
  "step_volume": 64134.51271946677,
  "step_fixed_volume": 64134.51271946692,
  "step_integration_error": 4.071109992273311e-16,
  "problem": null,
  "assertions": []
}
```
