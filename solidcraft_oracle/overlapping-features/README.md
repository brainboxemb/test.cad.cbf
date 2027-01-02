# overlapping-features

Upstream SolidCraft regression with independent material targets.

Source: https://github.com/tangency-labs/solidcraft/tree/90264cb2467e117663a5d322ad27c3f5b7319b68/tests/oracle/42-overlapping-patterns

```python
"""Upstream SolidCraft regression: overlapping features."""
from cbf import Circle, Circular, Parameter, Plane, Rectangle, Rectangular, Sketch

ring_radius_mm = Parameter(25)
with Sketch(Plane.XY) as stock:
    Rectangle(100,100)
plate = stock.extrude(5)
with Sketch(Plane.XY) as first:
    Circle(d=10).at(x=-30,y=-30)
hole = first.extrude(through_all=True)
plate = (plate-hole).pattern(hole,Rectangular(5,5,x=15,y=15))
with Sketch(Plane.XY) as second:
    Circle(d=10).at(x=ring_radius_mm)
hole = second.extrude(through_all=True)
model = (plate-hole).pattern(hole,Circular(8))
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 38487.06363385071,
    "bounds": [
      [
        -50,
        -50,
        0
      ],
      [
        50,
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
        "volume": 38487.06363385071,
        "bounds": [
          [
            -50.0,
            -50.0,
            -8.881784197001256e-16
          ],
          [
            50.0,
            50.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 38487.06363385071,
    "bounds": [
      [
        -50.0,
        -50.0,
        -8.881784197001256e-16
      ],
      [
        50.0,
        50.0,
        5.0
      ]
    ]
  },
  "step_volume": 38487.06363385073,
  "step_fixed_volume": 38487.06363385074,
  "step_integration_error": 6.173986947079682e-16,
  "problem": null,
  "assertions": []
}
```

### Actual native feature pattern targets

```json
{
  "expected": [
    1,
    1
  ],
  "patterns": [
    {
      "command": "solid.pattern.rectangular",
      "features": [
        "Opening 1"
      ],
      "bodies": []
    },
    {
      "command": "solid.pattern.circular",
      "features": [
        "Opening 2"
      ],
      "bodies": []
    }
  ],
  "errors": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 38487.06363385071 / 38487.064 | PASS |
| ring_radius_mm = 26 mm · [picture](solidcraft/edit-01.png) | 38484.974013549916 / 38484.974 | PASS |
| ring_radius_mm = 25 mm · [picture](solidcraft/edit-02.png) | 38487.06363385071 / 38487.064 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 38487.06363385071,
    "bounds": [
      [
        -50,
        -50,
        0
      ],
      [
        50,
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
        "volume": 38487.063633850754,
        "bounds": [
          [
            -50.0,
            -50.0,
            -1e-07
          ],
          [
            50.0,
            50.0,
            5.0000001
          ]
        ]
      }
    ],
    "volume": 38487.063633850754,
    "bounds": [
      [
        -50.0,
        -50.0,
        -1e-07
      ],
      [
        50.0,
        50.0,
        5.0000001
      ]
    ]
  },
  "step_volume": 38487.06363385173,
  "step_fixed_volume": 38487.06363385223,
  "step_integration_error": 5.428146656364412e-16,
  "problem": null,
  "assertions": []
}
```

### Actual native feature pattern targets

```json
{
  "expected": [
    1,
    1
  ],
  "patterns": [
    {
      "command": "rectangular_pattern",
      "features": [
        "F4"
      ],
      "bodies": []
    },
    {
      "command": "circular_pattern",
      "features": [
        "F7"
      ],
      "bodies": []
    }
  ],
  "errors": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 38487.063633850754 / 38487.064 | PASS |
| ring_radius_mm = 26 mm · [picture](mitcad/edit-01.png) | 38484.974013549945 / 38484.974 | PASS |
| ring_radius_mm = 25 mm · [picture](mitcad/edit-02.png) | 38487.063633850754 / 38487.064 | PASS |

All local probe coordinates and expected values are in result.json.
