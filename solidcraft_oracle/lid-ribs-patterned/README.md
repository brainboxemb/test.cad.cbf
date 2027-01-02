# lid-ribs-patterned

Upstream SolidCraft regression with independent material targets.

Source: https://github.com/tangency-labs/solidcraft/tree/90264cb2467e117663a5d322ad27c3f5b7319b68/examples/regressions/lid_ribs_flush_with_window.json

```python
"""Upstream SolidCraft regression: lid ribs patterned."""
from cbf import Anchor, Axis, Box, Edges, Linear, Parameter, Plane, Rectangle, Sketch

rib_height_mm = Parameter(11.7)

def box(x,y,z,length,width,height):
    """Make a box at the lower corner used in the original regression."""
    return Box(length,width,height,anchor=Anchor.BOTTOM).at(
        x=x+length/2,y=y+width/2,z=z)

stock = box(100,0,0,76.8,89.3,2.4)
lid = stock.fillet(3,Edges.along(Axis.Z,of=stock))
with Sketch(Plane.XY.offset(2.4)) as skirt:
    Rectangle(71.5,84).at(x=138.4,y=44.65) - Rectangle(68.5,81).at(x=138.4,y=44.65)
lid = lid+skirt.extrude(3)
lid = lid-box(104.4,5.4,-1,68,61,8)
lid = lid-box(116.4,72,-1,44,10,8)
lid = lid-box(127.4,84,2.4,22,6,4)
left = box(102.8,14,2.4,1.6,6,rib_height_mm)
lid = (lid+left).pattern(left,Linear(2,y=34))
right = box(172.4,14,2.4,1.6,6,rib_height_mm)
model = (lid+right).pattern(right,Linear(2,y=34))
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 7055.614401317539,
    "bounds": [
      [
        100,
        0,
        0
      ],
      [
        176.8,
        89.3,
        14.1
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
        "volume": 7055.614401317538,
        "bounds": [
          [
            100.0,
            0.0,
            0.0
          ],
          [
            176.8,
            89.3,
            14.1
          ]
        ]
      }
    ],
    "volume": 7055.614401317538,
    "bounds": [
      [
        100.0,
        0.0,
        0.0
      ],
      [
        176.8,
        89.3,
        14.1
      ]
    ]
  },
  "step_volume": 7055.61440131754,
  "step_fixed_volume": 7055.614401317539,
  "step_integration_error": 1.6597616709056518e-15,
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
        "Join 1"
      ],
      "bodies": []
    },
    {
      "command": "solid.pattern.rectangular",
      "features": [
        "Join 2"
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
| As built | 7055.614401317538 / 7055.614 | PASS |
| rib_height_mm = 13 mm · [picture](solidcraft/edit-01.png) | 7105.534401317532 / 7105.534 | PASS |
| rib_height_mm = 11.7 mm · [picture](solidcraft/edit-02.png) | 7055.614401317538 / 7055.614 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 7055.614401317539,
    "bounds": [
      [
        100,
        0,
        0
      ],
      [
        176.8,
        89.3,
        14.1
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
        "volume": 7055.614401317531,
        "bounds": [
          [
            100.0,
            -4.440892098500626e-16,
            0.0
          ],
          [
            176.8,
            89.3,
            14.1
          ]
        ]
      }
    ],
    "volume": 7055.614401317531,
    "bounds": [
      [
        100.0,
        -4.440892098500626e-16,
        0.0
      ],
      [
        176.8,
        89.3,
        14.1
      ]
    ]
  },
  "step_volume": 7055.614401317583,
  "step_fixed_volume": 7055.614401317588,
  "step_integration_error": 2.9982791474424286e-15,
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
        "F11"
      ],
      "bodies": []
    },
    {
      "command": "rectangular_pattern",
      "features": [
        "F13"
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
| As built | 7055.614401317531 / 7055.614 | PASS |
| rib_height_mm = 13 mm · [picture](mitcad/edit-01.png) | 7105.534401317544 / 7105.534 | PASS |
| rib_height_mm = 11.7 mm · [picture](mitcad/edit-02.png) | 7055.614401317531 / 7055.614 | PASS |

All local probe coordinates and expected values are in result.json.
