# guide-bolt

Original guide hardware envelope.

Source: https://github.com/brainboxemb/catalog.cad.cbpf/tree/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/subassemblies/bathroom_gap_shelf/

```python
"""Original guide bolt, in its installed Y-axis frame."""
from cbf import Axis, Cylinder, Outline, Parameter, Plane, Sketch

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


model = build_bolt()
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 574.275439943321,
    "bounds": [
      [
        -3.5,
        -4,
        -3.5
      ],
      [
        3.5,
        35,
        3.5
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
        "volume": 574.2754399433236,
        "bounds": [
          [
            -3.5,
            -4.0,
            -3.5
          ],
          [
            3.5000000000000004,
            35.0,
            3.5000000000000004
          ]
        ]
      }
    ],
    "volume": 574.2754399433236,
    "bounds": [
      [
        -3.5,
        -4.0,
        -3.5
      ],
      [
        3.5000000000000004,
        35.0,
        3.5000000000000004
      ]
    ]
  },
  "step_volume": 574.2754399433232,
  "step_fixed_volume": 574.2754399433232,
  "step_integration_error": 4.306319610667276e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 574.2754399433236 / 574.275 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 574.275439943321,
    "bounds": [
      [
        -3.5,
        -4,
        -3.5
      ],
      [
        3.5,
        35,
        3.5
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
        "volume": 574.275439943323,
        "bounds": [
          [
            -3.5,
            -4.0,
            -3.5
          ],
          [
            3.5,
            35.0,
            3.5
          ]
        ]
      }
    ],
    "volume": 574.275439943323,
    "bounds": [
      [
        -3.5,
        -4.0,
        -3.5
      ],
      [
        3.5,
        35.0,
        3.5
      ]
    ]
  },
  "step_volume": 574.2754399433229,
  "step_fixed_volume": 574.2754399433159,
  "step_integration_error": 4.1541938696666353e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 574.275439943323 / 574.275 | PASS |

All local probe coordinates and expected values are in result.json.
