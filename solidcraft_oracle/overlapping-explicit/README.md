# overlapping-explicit

Upstream SolidCraft regression with independent material targets.

Source: https://github.com/tangency-labs/solidcraft/tree/90264cb2467e117663a5d322ad27c3f5b7319b68/tests/oracle/42-overlapping-patterns

```python
"""Upstream SolidCraft regression: overlapping explicit."""
from math import cos,pi,sin
from cbf import Anchor, Box, Cylinder, Parameter

ring_radius_mm = Parameter(25)
plate = Box(100,100,5,anchor=Anchor.BOTTOM)
for i in range(5):
    for j in range(5):
        plate = plate-Cylinder(d=10,h=7).at(x=-30+15*i,y=-30+15*j,z=2.5)
for i in range(8):
    angle = i*pi/4
    plate = plate-Cylinder(d=10,h=7).at(
        x=ring_radius_mm*cos(angle),y=ring_radius_mm*sin(angle),z=2.5)
model = plate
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
        "volume": 38487.06363384776,
        "bounds": [
          [
            -50.0,
            -50.0,
            0.0
          ],
          [
            50.0,
            50.0,
            5.000000000000001
          ]
        ]
      }
    ],
    "volume": 38487.06363384776,
    "bounds": [
      [
        -50.0,
        -50.0,
        0.0
      ],
      [
        50.0,
        50.0,
        5.000000000000001
      ]
    ]
  },
  "step_volume": 38487.06363384778,
  "step_fixed_volume": 38487.06363384776,
  "step_integration_error": 6.068904866151965e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 38487.06363384776 / 38487.064 | PASS |
| ring_radius_mm = 26 mm · [picture](solidcraft/edit-01.png) | 38484.97401354696 / 38484.974 | PASS |
| ring_radius_mm = 25 mm · [picture](solidcraft/edit-02.png) | 38487.06363384776 / 38487.064 | PASS |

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
        "volume": 38487.06363384778,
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
    "volume": 38487.06363384778,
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
  "step_volume": 38487.06363384829,
  "step_fixed_volume": 38487.063633848295,
  "step_integration_error": 4.3791803650675325e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 38487.06363384778 / 38487.064 | PASS |
| ring_radius_mm = 26 mm · [picture](mitcad/edit-01.png) | 38484.97401354702 / 38484.974 | PASS |
| ring_radius_mm = 25 mm · [picture](mitcad/edit-02.png) | 38487.06363384778 / 38487.064 | PASS |

All local probe coordinates and expected values are in result.json.
