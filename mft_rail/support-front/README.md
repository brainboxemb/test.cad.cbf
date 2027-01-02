# support-front

Original complete open-frame M8 rail support with both entry bevels.

Source: https://github.com/brainboxemb/catalog.cad.cbpf/tree/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/assemblies/simple_mft_assembly/

```python
"""Original MFT open-frame seam support, front handing."""
from cbf import Axis, Edges, Linear, Outline, Parameter, Plane, Sketch

wall_thickness_mm = Parameter(5)
foot_thickness_mm = Parameter(6)
rail_bolt_diameter_mm = Parameter(8.5)
fixing_y_mm = Parameter(118)
pad_width_mm = Parameter(30)
rib_width_mm = Parameter(6)
mft_screw_diameter_mm = Parameter(8.5)
screwdriver_clearance_diameter_mm = Parameter(18)
screw_seat_thickness_mm = Parameter(5)

wall = wall_thickness_mm
foot_height = foot_thickness_mm
height = 27 + foot_height
pad = pad_width_mm
rib = rib_width_mm
near = fixing_y_mm - pad/2
far = fixing_y_mm + pad/2


def rounded_prism(points, rounded, h):
    """Draw the independent reference's exact rounded vertices."""
    with Sketch(Plane.XY) as profile:
        path = Outline(*points[0])
        for i, point in enumerate(points[1:], 1):
            path.line_to(*point, radius=2 if i in rounded else None)
        path.close(radius=2 if 0 in rounded else None)
    return profile.extrude(h)


def window(points):
    """A full-height opening, with all original R2 vertices rounded."""
    return rounded_prism(points, range(len(points)), height)


def rail_bore():
    """Revolve the complete two-bevel rail screw clearance section."""
    radius = rail_bolt_diameter_mm/2
    with Sketch(Plane.XZ) as section:
        (Outline(0,-1).line_to(radius+0.4,-1)
         .line_to(radius+0.4,0).line_to(radius,0.4)
         .line_to(radius,wall-0.4).line_to(radius+0.4,wall)
         .line_to(radius+0.4,wall+1).line_to(0,wall+1).close())
    return section.revolve(Axis.Y)


def worktop_tool():
    """M8 access from below, with the original flat washer seat."""
    a = screwdriver_clearance_diameter_mm/2
    b = mft_screw_diameter_mm/2
    seat = height-screw_seat_thickness_mm
    with Sketch(Plane.XZ) as section:
        (Outline(0,0).line_to(a+0.4,0).line_to(a,0.4)
         .line_to(a,seat).line_to(b,seat)
         .line_to(b,height-0.4).line_to(b+0.4,height)
         .line_to(0,height).close())
    return section.revolve(Axis.Y).move(x=fixing_x_mm,y=fixing_y_mm)

length_mm = Parameter(125)
fixing_x_mm = Parameter(35)
rail_bolt_end_offset_mm = Parameter(12.5)
length = length_mm
left = fixing_x_mm-pad/2
right = fixing_x_mm+pad/2
root_left = left
root_right = length-20
blank = rounded_prism([(0,0),(length,0),(length,wall),(root_right,wall),(right,near),(right,far),(left,far),(root_left,wall),(0,wall)], (2,3,5,6,7,8),height)
opening = window([(root_left+rib,wall),(root_right-rib,wall),(right-rib,near),(left+rib,near)])
frame = (blank-opening).chamfer(0.8,Edges.around(blank.top))
with Sketch(Plane.XY) as profile:
    (Outline(0,0).line_to(length,0,name="rail_joint")
     .line_to(length,-18,radius=2,name="end_right")
     .line_to(0,-18,radius=2,name="outer").close(name="end_left"))
foot = profile.extrude(foot_height)
foot_finished = foot.chamfer(0.8,*(Edges.between(foot.top,foot.face(name))
                             for name in ("end_right","outer","end_left")),tangent_chain=True)
body = (frame+foot_finished).chamfer(0.8,Edges.around(blank.bottom),Edges.around(foot.bottom))
first = rail_bolt_end_offset_mm
tool = rail_bore().rotate(x=-90).move(x=first,z=foot_height+13.5)
body = (body-tool).pattern(tool,Linear(2,x=length-2*first))
model = body-worktop_tool()
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 94152.32520618026,
    "bounds": [
      [
        0,
        -18,
        0
      ],
      [
        125,
        133,
        33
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
        "volume": 94152.32520618035,
        "bounds": [
          [
            -8.881784197001252e-16,
            -18.0,
            -3.3389957465601593e-13
          ],
          [
            125.00000000000001,
            133.0,
            33.000000000000014
          ]
        ]
      }
    ],
    "volume": 94152.32520618035,
    "bounds": [
      [
        -8.881784197001252e-16,
        -18.0,
        -3.3389957465601593e-13
      ],
      [
        125.00000000000001,
        133.0,
        33.000000000000014
      ]
    ]
  },
  "step_volume": 94152.3252061802,
  "step_fixed_volume": 94152.32520618015,
  "step_integration_error": 7.513005752753477e-16,
  "problem": null,
  "assertions": []
}
```

### Actual native feature pattern targets

```json
{
  "expected": [
    1
  ],
  "patterns": [
    {
      "command": "solid.pattern.rectangular",
      "features": [
        "Cut 1"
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
| As built | 94152.32520618035 / 94152.325 | PASS |
| rail_bolt_diameter_mm = 9 mm · [picture](solidcraft/edit-01.png) | 94083.10021205846 / 94083.100 | PASS |
| rail_bolt_diameter_mm = 8.5 mm · [picture](solidcraft/edit-02.png) | 94152.32520618035 / 94152.325 | PASS |
| screwdriver_clearance_diameter_mm = 19 mm · [picture](solidcraft/edit-03.png) | 93338.40138148831 / 93338.401 | PASS |
| screwdriver_clearance_diameter_mm = 18 mm · [picture](solidcraft/edit-04.png) | 94152.32520618035 / 94152.325 | PASS |
| mft_screw_diameter_mm = 9 mm · [picture](solidcraft/edit-05.png) | 94117.83837282556 / 94117.838 | PASS |
| mft_screw_diameter_mm = 8.5 mm · [picture](solidcraft/edit-06.png) | 94152.32520618035 / 94152.325 | PASS |
| screw_seat_thickness_mm = 4.5 mm · [picture](solidcraft/edit-07.png) | 94053.4632123627 / 94053.463 | PASS |
| screw_seat_thickness_mm = 5 mm · [picture](solidcraft/edit-08.png) | 94152.32520618035 / 94152.325 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 94152.32520618026,
    "bounds": [
      [
        0,
        -18,
        0
      ],
      [
        125,
        133,
        33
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
        "volume": 94152.32520618013,
        "bounds": [
          [
            -5.551115123125783e-17,
            -18.0,
            -1.304512053934559e-14
          ],
          [
            125.0,
            133.0,
            33.000000000000014
          ]
        ]
      }
    ],
    "volume": 94152.32520618013,
    "bounds": [
      [
        -5.551115123125783e-17,
        -18.0,
        -1.304512053934559e-14
      ],
      [
        125.0,
        133.0,
        33.000000000000014
      ]
    ]
  },
  "step_volume": 94152.32520618264,
  "step_fixed_volume": 94152.32520618304,
  "step_integration_error": 1.0274242655834745e-15,
  "problem": null,
  "assertions": []
}
```

### Actual native feature pattern targets

```json
{
  "expected": [
    1
  ],
  "patterns": [
    {
      "command": "rectangular_pattern",
      "features": [
        "F14"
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
| As built | 94152.32520618013 / 94152.325 | PASS |
| rail_bolt_diameter_mm = 9 mm · [picture](mitcad/edit-01.png) | 94083.10021205839 / 94083.100 | PASS |
| rail_bolt_diameter_mm = 8.5 mm · [picture](mitcad/edit-02.png) | 94152.32520618013 / 94152.325 | PASS |
| screwdriver_clearance_diameter_mm = 19 mm · [picture](mitcad/edit-03.png) | 93338.40138148822 / 93338.401 | PASS |
| screwdriver_clearance_diameter_mm = 18 mm · [picture](mitcad/edit-04.png) | 94152.32520618013 / 94152.325 | PASS |
| mft_screw_diameter_mm = 9 mm · [picture](mitcad/edit-05.png) | 94117.83837282532 / 94117.838 | PASS |
| mft_screw_diameter_mm = 8.5 mm · [picture](mitcad/edit-06.png) | 94152.32520618013 / 94152.325 | PASS |
| screw_seat_thickness_mm = 4.5 mm · [picture](mitcad/edit-07.png) | 94053.46321236264 / 94053.463 | PASS |
| screw_seat_thickness_mm = 5 mm · [picture](mitcad/edit-08.png) | 94152.32520618013 / 94152.325 | PASS |

All local probe coordinates and expected values are in result.json.
