# cover-original

Complete printed part with original or normal-offset dovetail section.

Source: https://github.com/brainboxemb/catalog.cad.cbpf/tree/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/subassemblies/bathroom_gap_shelf/

```python
"""Complete catalog cover; original section geometry."""
from cbf import (Axis, Box, Component, Cylinder, Dovetail, Edges, Linear, Outline,
                 Parameter, Plane, Rectangle, Rectangular, Sketch, Slot, cadmath)
gap_mm = Parameter(140)
drop_mm = Parameter(120)
bracket_width_mm = Parameter(18)
dovetail_clearance_mm = Parameter(0.3)

def polygon(points, radii=None):
    """Draw a closed profile, with radii assigned to its vertices."""
    radii = radii or {}
    path = Outline(*points[0])
    for i, point in enumerate(points[1:], 1):
        path.line_to(*point, radius=radii.get(i))
    path.close(radius=radii.get(0))


def opening(x, z, width, height, thickness):
    """Cut a rounded opening through the complete support thickness."""
    with Sketch(Plane.XZ) as profile:
        Rectangle(width, height, radius=4).at(x=x, y=z)
    return profile.extrude(thickness+2, centered=True)

def cheek():
    """The original 6 mm cheek, guide slot and six patterned windows."""
    thickness = bracket_width_mm/3
    with Sketch(Plane.XZ) as outline:
        polygon([(5,-drop_mm+2),(gap_mm-39,-drop_mm+2),
                 (gap_mm-24,-16),(5,-16)],{1:2})
    plate = outline.extrude(thickness,centered=True)
    with Sketch(Plane.XZ) as profile:
        Slot((17.5**2+70**2)**0.5+8.5,8.5).rotate(cadmath.atan(4)).at(x=gap_mm-47.25,y=-71)
    plate = plate-profile.extrude(thickness+2,centered=True)
    cutter = opening(24,-100,16,18,thickness)
    return (plate-cutter).pattern(cutter,Rectangular(2,3,x=32,z=32))


def bevel_wall(plate):
    """Two original 1 mm corner reliefs at the wall contact."""
    for z, direction in ((-16,-1),(-drop_mm+2,1)):
        with Sketch(Plane.XZ) as profile:
            polygon([(5,z),(6,z),(5,z+direction)])
        plate = plate-profile.extrude(8*bracket_width_mm/3+4,centered=True)
    return plate

def build_cover():
    """Original B2 cheek with one top-entry groove and a closed lower stop."""
    plate = cheek()
    thickness = bracket_width_mm/3
    inner = -thickness/2
    bottom = -108.3
    length = 92.8
    root = 1.2+dovetail_clearance_mm
    tip = 2.1+dovetail_clearance_mm
    depth = 3+dovetail_clearance_mm
    with Sketch(Plane.XY.offset(bottom)) as profile:
        polygon([(8.5-root,inner-0.5),(8.5+root,inner-0.5),(8.5+root,inner),
                 (8.5+tip,inner+depth),(8.5-tip,inner+depth),(8.5-root,inner)],{3:0.25,4:0.25})
    groove = profile.extrude(length)
    return bevel_wall(plate-groove)

model = build_cover()
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 48255.07645349,
    "bounds": [
      [
        5,
        -3,
        -118
      ],
      [
        116,
        3,
        -16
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
        "volume": 48255.076453511494,
        "bounds": [
          [
            5.0,
            -3.0000000000000004,
            -118.0
          ],
          [
            116.0,
            3.0000000000000004,
            -16.0
          ]
        ]
      }
    ],
    "volume": 48255.076453511494,
    "bounds": [
      [
        5.0,
        -3.0000000000000004,
        -118.0
      ],
      [
        116.0,
        3.0000000000000004,
        -16.0
      ]
    ]
  },
  "step_volume": 48255.07645351149,
  "step_fixed_volume": 48255.07645351149,
  "step_integration_error": 4.1894942821310106e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 48255.076453511494 / 48255.076 | PASS |
| gap_mm = 145 mm · [picture](solidcraft/edit-01.png) | 51315.07645351151 / 51315.076 | PASS |
| gap_mm = 140 mm · [picture](solidcraft/edit-02.png) | 48255.076453511494 / 48255.076 | PASS |
| dovetail_clearance_mm = 0.4 mm · [picture](solidcraft/edit-03.png) | 48156.24204695601 / 48156.242 | PASS |
| dovetail_clearance_mm = 0.3 mm · [picture](solidcraft/edit-04.png) | 48255.076453511494 / 48255.076 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 48255.07645349,
    "bounds": [
      [
        5,
        -3,
        -118
      ],
      [
        116,
        3,
        -16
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
        "volume": 48255.07645351153,
        "bounds": [
          [
            5.0,
            -3.0000000000000036,
            -118.0
          ],
          [
            116.0,
            3.0,
            -16.0
          ]
        ]
      }
    ],
    "volume": 48255.07645351153,
    "bounds": [
      [
        5.0,
        -3.0000000000000036,
        -118.0
      ],
      [
        116.0,
        3.0,
        -16.0
      ]
    ]
  },
  "step_volume": 48255.07645350406,
  "step_fixed_volume": 48255.07645350431,
  "step_integration_error": 1.2851556375028643e-15,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 48255.07645351153 / 48255.076 | PASS |
| gap_mm = 145 mm · [picture](mitcad/edit-01.png) | 51315.07645351152 / 51315.076 | PASS |
| gap_mm = 140 mm · [picture](mitcad/edit-02.png) | 48255.07645351153 / 48255.076 | PASS |
| dovetail_clearance_mm = 0.4 mm · [picture](mitcad/edit-03.png) | 48156.24204695603 / 48156.242 | PASS |
| dovetail_clearance_mm = 0.3 mm · [picture](mitcad/edit-04.png) | 48255.07645351153 / 48255.076 | PASS |

All local probe coordinates and expected values are in result.json.
