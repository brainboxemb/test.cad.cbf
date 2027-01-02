# guide-sleeve

Original guide hardware envelope.

Source: https://github.com/brainboxemb/catalog.cad.cbpf/tree/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/subassemblies/bathroom_gap_shelf/

```python
"""Original guide sleeve, in its installed Y-axis frame."""
from cbf import Axis, Cylinder, Outline, Parameter, Plane, Sketch

sleeve_length_mm = Parameter(6.6)

def hexagon(flats):
    """Draw a regular hexagon with horizontal flats in the XZ sketch."""
    r = flats / 3**0.5
    points = [(r,0),(r/2,flats/2),(-r/2,flats/2),
              (-r,0),(-r/2,-flats/2),(r/2,-flats/2)]
    path = Outline(*points[0])
    for point in points[1:]:
        path.line_to(*point)
    path.close()


def build_bolt():
    """M4 x 35 socket head screw, with the original thread-free envelope."""
    head = Cylinder(d=7,h=4,axis=Axis.Y).at(y=-2)
    shaft = Cylinder(d=4,h=35.5,axis=Axis.Y).at(y=17.25)
    with Sketch(Plane.XZ) as socket:
        hexagon(3)
    return head+shaft-socket.extrude(3,centered=True).move(y=-3)


def ring(diameter,length):
    """Through-bored guide sleeve or washer along Y."""
    blank = Cylinder(d=diameter,h=length,axis=Axis.Y)
    bore = Cylinder(d=4.3,h=length+2,axis=Axis.Y)
    return blank-bore


def build_nut():
    """Original hexagonal M4 locknut envelope without threads."""
    with Sketch(Plane.XZ) as profile:
        hexagon(7)
    return profile.extrude(5,centered=True)-Cylinder(d=4.3,h=7,axis=Axis.Y)


model = ring(8,sleeve_length_mm)
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 235.90690474703797,
    "bounds": [
      [
        -4,
        -3.3,
        -4
      ],
      [
        4,
        3.3,
        4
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
        "volume": 235.9069047470379,
        "bounds": [
          [
            -4.0,
            -3.3000000000000003,
            -4.000000000000001
          ],
          [
            4.000000000000001,
            3.3000000000000003,
            4.0
          ]
        ]
      }
    ],
    "volume": 235.9069047470379,
    "bounds": [
      [
        -4.0,
        -3.3000000000000003,
        -4.000000000000001
      ],
      [
        4.000000000000001,
        3.3000000000000003,
        4.0
      ]
    ]
  },
  "step_volume": 235.90690474703774,
  "step_fixed_volume": 235.90690474703777,
  "step_integration_error": 3.6696502544378034e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 235.9069047470379 / 235.907 | PASS |
| sleeve_length_mm = 7 mm · [picture](solidcraft/edit-01.png) | 250.20429291352502 / 250.204 | PASS |
| sleeve_length_mm = 6.6 mm · [picture](solidcraft/edit-02.png) | 235.9069047470379 / 235.907 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 235.90690474703797,
    "bounds": [
      [
        -4,
        -3.3,
        -4
      ],
      [
        4,
        3.3,
        4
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
        "volume": 235.90690474703786,
        "bounds": [
          [
            -4.0,
            -3.3,
            -4.0
          ],
          [
            4.0,
            3.3,
            4.0
          ]
        ]
      }
    ],
    "volume": 235.90690474703786,
    "bounds": [
      [
        -4.0,
        -3.3,
        -4.0
      ],
      [
        4.0,
        3.3,
        4.0
      ]
    ]
  },
  "step_volume": 235.90690474703797,
  "step_fixed_volume": 235.9069047470432,
  "step_integration_error": 1.892471813081641e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 235.90690474703786 / 235.907 | PASS |
| sleeve_length_mm = 7 mm · [picture](mitcad/edit-01.png) | 250.20429291352497 / 250.204 | PASS |
| sleeve_length_mm = 6.6 mm · [picture](mitcad/edit-02.png) | 235.90690474703786 / 235.907 | PASS |

All local probe coordinates and expected values are in result.json.
