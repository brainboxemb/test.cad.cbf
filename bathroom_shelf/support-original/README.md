# support-original

Complete printed part with original or normal-offset dovetail section.

Source: https://github.com/brainboxemb/catalog.cad.cbpf/tree/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/subassemblies/bathroom_gap_shelf/

```python
"""Complete catalog support; original section geometry."""
from cbf import (Axis, Box, Component, Cylinder, Dovetail, Edges, Linear, Outline,
                 Parameter, Plane, Rectangle, Rectangular, Sketch, Slot, cadmath)
gap_mm = Parameter(140)
drop_mm = Parameter(120)
bracket_width_mm = Parameter(18)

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

def build_support():
    """Original tapered A plate, six windows, two bores, rail and three pads."""
    thickness = bracket_width_mm*2/3
    with Sketch(Plane.XZ) as outline:
        (Outline(gap_mm-55,-drop_mm).line_to(gap_mm,-drop_mm,radius=3,name="bottom")
         .line_to(gap_mm,0,name="cabinet").line_to(8,0,radius=2,name="seat")
         .close(radius=2,name="diagonal"))
    stock = outline.extrude(thickness,centered=True)
    plate = stock.chamfer(2,Edges.between(stock.face("cabinet"),stock.face("seat")))
    bore = Cylinder(d=4.5,h=thickness+2,axis=Axis.Y).at(x=gap_mm-54,z=-106)
    plate = (plate-bore).pattern(bore,Linear(2,x=7.5,z=30))
    outer = opening(gap_mm-22,-drop_mm+28,24,20,thickness)
    plate = (plate-outer).pattern(outer,Linear(3,z=32))
    inner = opening(gap_mm-54,-60,24,20,thickness)
    plate = (plate-inner).pattern(inner,Linear(2,z=32))
    plate = plate-opening(gap_mm-86,-28,24,20,thickness)
    length = gap_mm-6-12
    root = 3.5
    tip = thickness/2
    with Sketch(Plane.YZ.offset(12)) as profile:
        polygon([(-root,-0.5),(root,-0.5),(root,0),(tip,2.5),
                 (tip,3.1),(-tip,3.1),(-tip,2.5),(-root,0)],{4:0.2,5:0.2})
    rail = profile.extrude(length)
    plate = plate+rail
    pocket = Cylinder(d=8.4,h=1.5,axis=Axis.X).at(x=gap_mm-0.25,z=-96)
    return (plate-pocket).pattern(pocket,Linear(3,z=36))

model = build_support()
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 104208.89154204,
    "bounds": [
      [
        9.65966337,
        -6,
        -120
      ],
      [
        140,
        6,
        3.1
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
        "volume": 104208.89154206033,
        "bounds": [
          [
            9.659663370269374,
            -6.000000000000002,
            -120.0
          ],
          [
            140.0,
            6.0,
            3.1
          ]
        ]
      }
    ],
    "volume": 104208.89154206033,
    "bounds": [
      [
        9.659663370269374,
        -6.000000000000002,
        -120.0
      ],
      [
        140.0,
        6.0,
        3.1
      ]
    ]
  },
  "step_volume": 104208.89154206045,
  "step_fixed_volume": 104208.89154206045,
  "step_integration_error": 7.692951610493822e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 104208.89154206033 / 104208.892 | PASS |
| gap_mm = 145 mm · [picture](solidcraft/edit-01.png) | 107961.3467603856 / 107961.347 | PASS |
| gap_mm = 140 mm · [picture](solidcraft/edit-02.png) | 104208.89154206033 / 104208.892 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 104208.89154204,
    "bounds": [
      [
        9.65966337,
        -6,
        -120
      ],
      [
        140,
        6,
        3.1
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
        "volume": 104208.89154206023,
        "bounds": [
          [
            9.659663370269374,
            -6.000000000000001,
            -120.0
          ],
          [
            140.0,
            6.0,
            3.1
          ]
        ]
      }
    ],
    "volume": 104208.89154206023,
    "bounds": [
      [
        9.659663370269374,
        -6.000000000000001,
        -120.0
      ],
      [
        140.0,
        6.0,
        3.1
      ]
    ]
  },
  "step_volume": 104208.89154203933,
  "step_fixed_volume": 104208.89154203942,
  "step_integration_error": 6.701415625141257e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 104208.89154206023 / 104208.892 | PASS |
| gap_mm = 145 mm · [picture](mitcad/edit-01.png) | 107961.34676038478 / 107961.347 | PASS |
| gap_mm = 140 mm · [picture](mitcad/edit-02.png) | 104208.89154206023 / 104208.892 | PASS |

All local probe coordinates and expected values are in result.json.
