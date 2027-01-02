# corner-rear

Original complete open-frame M8 rail support with both entry bevels.

Source: https://github.com/brainboxemb/catalog.cad.cbpf/tree/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/assemblies/simple_mft_assembly/

```python
"""Original MFT open-frame corner bracket, rear handing."""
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

arm_length_mm = Parameter(75)
long_arm_mm = Parameter(145)
fixing_x_mm = Parameter(34)
rail_hole_first_mm = Parameter(12.5)
rail_hole_second_mm = Parameter(62.5)

arm = arm_length_mm
long = long_arm_mm
left = fixing_x_mm-pad/2
right = fixing_x_mm+pad/2
blank = rounded_prism([(0,0),(arm,0),(arm,wall),(right,wall),(right,far),
                       (left,far),(wall,far+2),(wall,long),(0,long)],
                      (2,3,4,5,6,7),height)
lower = window([(wall,wall),(right-rib,wall),(right-rib,near),(left,near),(wall,near-8)])
upper = window([(wall,near-8+rib),(left,near+rib),(left,far-rib),(wall,far+2-rib)])
frame = blank-lower-upper
frame = frame.chamfer(0.8,Edges.around(blank.top))

with Sketch(Plane.XY) as profile:
    (Outline(0,0).line_to(arm,0,name="seat_x")
     .line_to(arm,-18,radius=2,name="end_x")
     .line_to(0,-18,name="outer_x")
     .arc_to(-18,0,through=(-18*2**-0.5,-18*2**-0.5),name="round")
     .line_to(-18,long,radius=2,name="outer_y")
     .line_to(0,long,name="end_y").close(name="seat_y"))
foot = profile.extrude(foot_height)
foot_finished = foot.chamfer(0.8,*(Edges.between(foot.top,foot.face(name))
                             for name in ("end_x","outer_x","round","outer_y","end_y")),
                             tangent_chain=True)
body = (frame+foot_finished).chamfer(0.8,Edges.around(blank.bottom),Edges.around(foot.bottom))
z = foot_height+13.5
spacing = rail_hole_second_mm-rail_hole_first_mm
short = rail_bore().rotate(x=-90).move(x=rail_hole_first_mm,z=z)
body = (body-short).pattern(short,Linear(2,x=spacing))
long_bore = rail_bore().rotate(y=90).move(y=rail_hole_first_mm,z=z)
body = (body-long_bore).pattern(long_bore,Linear(2,y=spacing))
body = body-worktop_tool()
model = body.rotate(z=-45).mirror(Plane.XZ).rotate(z=45)
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 106440.77072947191,
    "bounds": [
      [
        -18,
        -18,
        0
      ],
      [
        145,
        75,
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
        "volume": 106440.77072947146,
        "bounds": [
          [
            -18.000000000000046,
            -18.000000000000036,
            -1.9895196601282808e-13
          ],
          [
            145.00000000000006,
            75.00000000000003,
            33.00000000000011
          ]
        ]
      }
    ],
    "volume": 106440.77072947146,
    "bounds": [
      [
        -18.000000000000046,
        -18.000000000000036,
        -1.9895196601282808e-13
      ],
      [
        145.00000000000006,
        75.00000000000003,
        33.00000000000011
      ]
    ]
  },
  "step_volume": 106440.77072946836,
  "step_fixed_volume": 106440.7707294686,
  "step_integration_error": 1.0674663512431665e-15,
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
        "Cut 1"
      ],
      "bodies": []
    },
    {
      "command": "solid.pattern.rectangular",
      "features": [
        "Cut 2"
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
| As built | 106440.77072947146 / 106440.771 | PASS |
| rail_bolt_diameter_mm = 9 mm · [picture](solidcraft/edit-01.png) | 106302.32074122765 / 106302.321 | PASS |
| rail_bolt_diameter_mm = 8.5 mm · [picture](solidcraft/edit-02.png) | 106440.77072947146 / 106440.771 | PASS |
| screwdriver_clearance_diameter_mm = 19 mm · [picture](solidcraft/edit-03.png) | 105626.84690477945 / 105626.847 | PASS |
| screwdriver_clearance_diameter_mm = 18 mm · [picture](solidcraft/edit-04.png) | 106440.77072947146 / 106440.771 | PASS |
| mft_screw_diameter_mm = 9 mm · [picture](solidcraft/edit-05.png) | 106406.28389611655 / 106406.284 | PASS |
| mft_screw_diameter_mm = 8.5 mm · [picture](solidcraft/edit-06.png) | 106440.77072947146 / 106440.771 | PASS |
| screw_seat_thickness_mm = 4.5 mm · [picture](solidcraft/edit-07.png) | 106341.90873565381 / 106341.909 | PASS |
| screw_seat_thickness_mm = 5 mm · [picture](solidcraft/edit-08.png) | 106440.77072947146 / 106440.771 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 106440.77072947191,
    "bounds": [
      [
        -18,
        -18,
        0
      ],
      [
        145,
        75,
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
        "volume": 106440.77072947189,
        "bounds": [
          [
            -17.999999999999996,
            -18.00000000000006,
            -6.439293542825908e-15
          ],
          [
            145.0,
            75.0,
            33.00000000000001
          ]
        ]
      }
    ],
    "volume": 106440.77072947189,
    "bounds": [
      [
        -17.999999999999996,
        -18.00000000000006,
        -6.439293542825908e-15
      ],
      [
        145.0,
        75.0,
        33.00000000000001
      ]
    ]
  },
  "step_volume": 106440.77072947033,
  "step_fixed_volume": 106440.77072946992,
  "step_integration_error": 7.020678387329889e-16,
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
        "F16"
      ],
      "bodies": []
    },
    {
      "command": "rectangular_pattern",
      "features": [
        "F20"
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
| As built | 106440.77072947189 / 106440.771 | PASS |
| rail_bolt_diameter_mm = 9 mm · [picture](mitcad/edit-01.png) | 106302.3207412281 / 106302.321 | PASS |
| rail_bolt_diameter_mm = 8.5 mm · [picture](mitcad/edit-02.png) | 106440.77072947189 / 106440.771 | PASS |
| screwdriver_clearance_diameter_mm = 19 mm · [picture](mitcad/edit-03.png) | 105626.84690477977 / 105626.847 | PASS |
| screwdriver_clearance_diameter_mm = 18 mm · [picture](mitcad/edit-04.png) | 106440.77072947189 / 106440.771 | PASS |
| mft_screw_diameter_mm = 9 mm · [picture](mitcad/edit-05.png) | 106406.28389611706 / 106406.284 | PASS |
| mft_screw_diameter_mm = 8.5 mm · [picture](mitcad/edit-06.png) | 106440.77072947189 / 106440.771 | PASS |
| screw_seat_thickness_mm = 4.5 mm · [picture](mitcad/edit-07.png) | 106341.9087356543 / 106341.909 | PASS |
| screw_seat_thickness_mm = 5 mm · [picture](mitcad/edit-08.png) | 106440.77072947189 / 106440.771 | PASS |

All local probe coordinates and expected values are in result.json.
