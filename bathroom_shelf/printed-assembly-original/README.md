# printed-assembly-original

Seven printed parts, linked copies and original travel states, no guide hardware.

Source: https://github.com/brainboxemb/catalog.cad.cbpf/tree/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/subassemblies/bathroom_gap_shelf/

```python
"""All seven original printed parts in the adjustable shelf, without guide hardware."""
from cbf import (Axis, Box, Component, Cylinder, Dovetail, Edges, Linear, Outline,
                 Parameter, Plane, Rectangle, Rectangular, Sketch, Slot, cadmath)
gap_mm = Parameter(140)
bracket_width_mm = Parameter(18)
overlap_mm = Parameter(20)
shelf_length_mm = Parameter(220)
board_thickness_mm = Parameter(7)
rim_height_mm = Parameter(3)
rim_width_mm = Parameter(2.5)
bracket_spacing_mm = Parameter(130)
dovetail_clearance_mm = Parameter(0.3)
drop_mm = Parameter(120)
travel_mm = Parameter(20)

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

def build_tray():
    """Complete original tray, including both blind grooves and all pad seats."""
    end = gap_mm + overlap_mm - 5
    width = end - 1
    center = (end+1)/2
    height = board_thickness_mm + rim_height_mm
    with Sketch(Plane.XY) as outline:
        Rectangle(width, shelf_length_mm, radius=5).at(x=center)
    board = outline.extrude(height)
    with Sketch(Plane.XY.offset(height)) as recess:
        Rectangle(width-2*rim_width_mm, shelf_length_mm-2*rim_width_mm,
                  radius=5-rim_width_mm).at(x=center)
    board = board - recess.extrude(-rim_height_mm)
    length = gap_mm - 6 + 0.5 - 5
    root = 3.5+dovetail_clearance_mm
    tip = bracket_width_mm/3+dovetail_clearance_mm
    with Sketch(Plane.YZ) as profile:
        polygon([(-root,-0.5),(root,-0.5),(root,0),(tip,2.5),
                 (tip,3.1+dovetail_clearance_mm),(-tip,3.1+dovetail_clearance_mm),
                 (-tip,2.5),(-root,0)])
    groove = profile.extrude(length).move(y=-bracket_spacing_mm/2)
    board = (board-groove).pattern(groove, Linear(2, y=bracket_spacing_mm))
    pocket = Cylinder(d=8.4,h=1.5).at(x=gap_mm+overlap_mm/2-5,
                                     y=-shelf_length_mm/2+30,z=0.25)
    return (board-pocket).pattern(pocket, Linear(3,y=(shelf_length_mm-60)/2))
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

def build_housing():
    """Original B1 wall bridge and three short keys, then wall pad recesses."""
    plate = cheek()
    thickness = bracket_width_mm/3
    space = 2*thickness+0.6
    mating = thickness/2+space
    plate = plate+Box(5,space+0.5,drop_mm-18).at(
        x=7.5,y=thickness/2+(space-0.5)/2,z=(-drop_mm+2-16)/2)
    for z in (-108,-76,-44):
        with Sketch(Plane.XY.offset(z)) as profile:
            polygon([(7.3,mating-0.5),(9.7,mating-0.5),(9.7,mating),
                     (10.6,mating+3),(6.4,mating+3),(7.3,mating)],{3:0.35,4:0.35})
        key = profile.extrude(22)
        plate = plate+key
    plate = bevel_wall(plate)
    pocket = Cylinder(d=8.4,h=1.5,axis=Axis.X).at(x=5.25,y=thickness+0.3,z=-100)
    return (plate-pocket).pattern(pocket,Linear(3,z=32))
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

with Component("Bathroom Gap Shelf") as model:
    with Component("Support") as support:
        build_support()
    support.copy().move(y=bracket_spacing_mm/2)
    support.move(y=-bracket_spacing_mm/2)
    shift_x = 2-travel_mm/4
    side = bracket_width_mm/2+0.3
    with Component("Housing") as housing:
        build_housing()
    housing.copy().move(x=shift_x,y=bracket_spacing_mm/2-side,z=-travel_mm)
    housing.move(x=shift_x,y=-bracket_spacing_mm/2-side,z=-travel_mm)
    with Component("Cover") as cover:
        build_cover()
    cover.copy().move(x=shift_x,y=bracket_spacing_mm/2+side,z=-travel_mm)
    cover.move(x=shift_x,y=-bracket_spacing_mm/2+side,z=-travel_mm)
    with Component("Tray") as tray:
        build_tray()
    tray.move(x=5)
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 650519.22562417,
    "bounds": [
      [
        2.0,
        -110,
        -138
      ],
      [
        160,
        110,
        10
      ]
    ],
    "solids": 7,
    "error": null,
    "parts": [
      {
        "name": "Support L",
        "volume": 104208.89154204,
        "bounds": [
          [
            9.65966337,
            -71,
            -120
          ],
          [
            140,
            -59,
            3.1
          ]
        ]
      },
      {
        "name": "Housing L",
        "volume": 56332.3397076,
        "bounds": [
          [
            2.0,
            -77.3,
            -138
          ],
          [
            113.0,
            -55.699999999999996,
            -36
          ]
        ]
      },
      {
        "name": "Cover L",
        "volume": 48255.07645349,
        "bounds": [
          [
            2.0,
            -58.7,
            -138
          ],
          [
            113.0,
            -52.7,
            -36
          ]
        ]
      },
      {
        "name": "Support R",
        "volume": 104208.89154204,
        "bounds": [
          [
            9.65966337,
            59,
            -120
          ],
          [
            140,
            71,
            3.1
          ]
        ]
      },
      {
        "name": "Housing R",
        "volume": 56332.3397076,
        "bounds": [
          [
            2.0,
            52.7,
            -138
          ],
          [
            113.0,
            74.30000000000001,
            -36
          ]
        ]
      },
      {
        "name": "Cover R",
        "volume": 48255.07645349,
        "bounds": [
          [
            2.0,
            71.3,
            -138
          ],
          [
            113.0,
            77.3,
            -36
          ]
        ]
      },
      {
        "name": "Tray",
        "volume": 232926.61021791,
        "bounds": [
          [
            6,
            -110,
            0
          ],
          [
            160,
            110,
            10
          ]
        ]
      }
    ]
  },
  "measured": {
    "solids": 7,
    "parts": [
      {
        "volume": 104208.89154206033,
        "bounds": [
          [
            9.659663370269374,
            -71.0,
            -120.0
          ],
          [
            140.0,
            -59.0,
            3.1
          ]
        ]
      },
      {
        "volume": 104208.89154206033,
        "bounds": [
          [
            9.659663370269374,
            59.0,
            -120.0
          ],
          [
            140.0,
            71.0,
            3.1
          ]
        ]
      },
      {
        "volume": 56332.33970762913,
        "bounds": [
          [
            2.0,
            -77.3,
            -138.0
          ],
          [
            113.0,
            -55.699999999999996,
            -36.0
          ]
        ]
      },
      {
        "volume": 56332.33970762913,
        "bounds": [
          [
            2.0,
            52.7,
            -138.0
          ],
          [
            113.0,
            74.30000000000001,
            -36.0
          ]
        ]
      },
      {
        "volume": 48255.076453511494,
        "bounds": [
          [
            2.0,
            -58.7,
            -138.0
          ],
          [
            113.0,
            -52.7,
            -36.0
          ]
        ]
      },
      {
        "volume": 48255.076453511494,
        "bounds": [
          [
            2.0,
            71.3,
            -138.0
          ],
          [
            113.0,
            77.3,
            -36.0
          ]
        ]
      },
      {
        "volume": 232926.6102179147,
        "bounds": [
          [
            6.0,
            -110.0,
            -4.440892098500626e-16
          ],
          [
            160.0,
            110.0,
            10.0
          ]
        ]
      }
    ],
    "volume": 650519.2256243166,
    "bounds": [
      [
        2.0,
        -110.0,
        -138.0
      ],
      [
        160.0,
        110.0,
        10.0
      ]
    ]
  },
  "step_volume": 650519.2256243166,
  "step_fixed_volume": 650519.2256243167,
  "step_integration_error": 2.3529174142470714e-15,
  "problem": null,
  "assertions": []
}
```

### Individual assembly solids and interference

```json
{
  "expected": [
    {
      "name": "Support L",
      "volume": 104208.89154204,
      "bounds": [
        [
          9.65966337,
          -71,
          -120
        ],
        [
          140,
          -59,
          3.1
        ]
      ]
    },
    {
      "name": "Housing L",
      "volume": 56332.3397076,
      "bounds": [
        [
          2.0,
          -77.3,
          -138
        ],
        [
          113.0,
          -55.699999999999996,
          -36
        ]
      ]
    },
    {
      "name": "Cover L",
      "volume": 48255.07645349,
      "bounds": [
        [
          2.0,
          -58.7,
          -138
        ],
        [
          113.0,
          -52.7,
          -36
        ]
      ]
    },
    {
      "name": "Support R",
      "volume": 104208.89154204,
      "bounds": [
        [
          9.65966337,
          59,
          -120
        ],
        [
          140,
          71,
          3.1
        ]
      ]
    },
    {
      "name": "Housing R",
      "volume": 56332.3397076,
      "bounds": [
        [
          2.0,
          52.7,
          -138
        ],
        [
          113.0,
          74.30000000000001,
          -36
        ]
      ]
    },
    {
      "name": "Cover R",
      "volume": 48255.07645349,
      "bounds": [
        [
          2.0,
          71.3,
          -138
        ],
        [
          113.0,
          77.3,
          -36
        ]
      ]
    },
    {
      "name": "Tray",
      "volume": 232926.61021791,
      "bounds": [
        [
          6,
          -110,
          0
        ],
        [
          160,
          110,
          10
        ]
      ]
    }
  ],
  "native": [
    {
      "volume": 104208.89154206033,
      "bounds": [
        [
          9.659663370269374,
          -71.0,
          -120.0
        ],
        [
          140.0,
          -59.0,
          3.1
        ]
      ]
    },
    {
      "volume": 104208.89154206033,
      "bounds": [
        [
          9.659663370269374,
          59.0,
          -120.0
        ],
        [
          140.0,
          71.0,
          3.1
        ]
      ]
    },
    {
      "volume": 56332.33970762913,
      "bounds": [
        [
          2.0,
          -77.3,
          -138.0
        ],
        [
          113.0,
          -55.699999999999996,
          -36.0
        ]
      ]
    },
    {
      "volume": 56332.33970762913,
      "bounds": [
        [
          2.0,
          52.7,
          -138.0
        ],
        [
          113.0,
          74.30000000000001,
          -36.0
        ]
      ]
    },
    {
      "volume": 48255.076453511494,
      "bounds": [
        [
          2.0,
          -58.7,
          -138.0
        ],
        [
          113.0,
          -52.7,
          -36.0
        ]
      ]
    },
    {
      "volume": 48255.076453511494,
      "bounds": [
        [
          2.0,
          71.3,
          -138.0
        ],
        [
          113.0,
          77.3,
          -36.0
        ]
      ]
    },
    {
      "volume": 232926.6102179147,
      "bounds": [
        [
          6.0,
          -110.0,
          -4.440892098500626e-16
        ],
        [
          160.0,
          110.0,
          10.0
        ]
      ]
    }
  ],
  "step": [
    {
      "volume": 104208.89154206043,
      "bounds": [
        [
          9.659663370269374,
          -71.0,
          -120.0
        ],
        [
          140.0,
          -59.0,
          3.1
        ]
      ]
    },
    {
      "volume": 104208.89154206043,
      "bounds": [
        [
          9.659663370269374,
          59.0,
          -120.0
        ],
        [
          140.0,
          71.0,
          3.1
        ]
      ]
    },
    {
      "volume": 56332.33970762914,
      "bounds": [
        [
          2.0,
          -77.3,
          -138.0
        ],
        [
          113.0,
          -55.699999999999996,
          -35.999999999999986
        ]
      ]
    },
    {
      "volume": 56332.33970762914,
      "bounds": [
        [
          2.0,
          52.7,
          -138.0
        ],
        [
          113.0,
          74.30000000000001,
          -35.999999999999986
        ]
      ]
    },
    {
      "volume": 48255.0764535115,
      "bounds": [
        [
          1.9999999999999951,
          -58.7,
          -138.0
        ],
        [
          113.0,
          -52.7,
          -35.999999999999986
        ]
      ]
    },
    {
      "volume": 48255.07645351151,
      "bounds": [
        [
          1.9999999999999951,
          71.3,
          -138.0
        ],
        [
          113.0,
          77.3,
          -35.999999999999986
        ]
      ]
    },
    {
      "volume": 232926.61021791457,
      "bounds": [
        [
          6.0,
          -110.0,
          -3.651223948496707e-15
        ],
        [
          160.0,
          110.0,
          10.0
        ]
      ]
    }
  ],
  "overlaps": [
    {
      "first": 1,
      "second": 2,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 3,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 4,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 5,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 6,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 7,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 3,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 4,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 5,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 6,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 7,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 4,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 5,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 6,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 7,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 5,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 6,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 7,
      "volume": 0.0
    },
    {
      "first": 5,
      "second": 6,
      "volume": 0.0
    },
    {
      "first": 5,
      "second": 7,
      "volume": 0.0
    },
    {
      "first": 6,
      "second": 7,
      "volume": 0.0
    }
  ]
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 650519.2256243166 / 650519.226 | PASS |
| travel_mm = 0 mm · [picture](solidcraft/edit-01.png) | 650519.2256243166 / 650519.226 | PASS |
| travel_mm = 40 mm · [picture](solidcraft/edit-02.png) | 650519.2256243166 / 650519.226 | PASS |
| travel_mm = 20 mm · [picture](solidcraft/edit-03.png) | 650519.2256243166 / 650519.226 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 650519.22562417,
    "bounds": [
      [
        2.0,
        -110,
        -138
      ],
      [
        160,
        110,
        10
      ]
    ],
    "solids": 7,
    "error": null,
    "parts": [
      {
        "name": "Support L",
        "volume": 104208.89154204,
        "bounds": [
          [
            9.65966337,
            -71,
            -120
          ],
          [
            140,
            -59,
            3.1
          ]
        ]
      },
      {
        "name": "Housing L",
        "volume": 56332.3397076,
        "bounds": [
          [
            2.0,
            -77.3,
            -138
          ],
          [
            113.0,
            -55.699999999999996,
            -36
          ]
        ]
      },
      {
        "name": "Cover L",
        "volume": 48255.07645349,
        "bounds": [
          [
            2.0,
            -58.7,
            -138
          ],
          [
            113.0,
            -52.7,
            -36
          ]
        ]
      },
      {
        "name": "Support R",
        "volume": 104208.89154204,
        "bounds": [
          [
            9.65966337,
            59,
            -120
          ],
          [
            140,
            71,
            3.1
          ]
        ]
      },
      {
        "name": "Housing R",
        "volume": 56332.3397076,
        "bounds": [
          [
            2.0,
            52.7,
            -138
          ],
          [
            113.0,
            74.30000000000001,
            -36
          ]
        ]
      },
      {
        "name": "Cover R",
        "volume": 48255.07645349,
        "bounds": [
          [
            2.0,
            71.3,
            -138
          ],
          [
            113.0,
            77.3,
            -36
          ]
        ]
      },
      {
        "name": "Tray",
        "volume": 232926.61021791,
        "bounds": [
          [
            6,
            -110,
            0
          ],
          [
            160,
            110,
            10
          ]
        ]
      }
    ]
  },
  "measured": {
    "solids": 7,
    "parts": [
      {
        "volume": 104208.89154206023,
        "bounds": [
          [
            9.659663370269374,
            -71.0,
            -120.0
          ],
          [
            140.0,
            -59.0,
            3.1
          ]
        ]
      },
      {
        "volume": 104208.89154206023,
        "bounds": [
          [
            9.659663370269374,
            59.0,
            -120.0
          ],
          [
            140.0,
            71.0,
            3.1
          ]
        ]
      },
      {
        "volume": 56332.33970762914,
        "bounds": [
          [
            1.9999999999999996,
            -77.3,
            -138.0
          ],
          [
            113.0,
            -55.699999999999996,
            -35.999999999999986
          ]
        ]
      },
      {
        "volume": 56332.33970762914,
        "bounds": [
          [
            1.9999999999999996,
            52.7,
            -138.0
          ],
          [
            113.0,
            74.30000000000001,
            -35.999999999999986
          ]
        ]
      },
      {
        "volume": 48255.07645351153,
        "bounds": [
          [
            1.9999999999999996,
            -58.70000000000001,
            -138.0
          ],
          [
            113.0,
            -52.7,
            -35.999999999999986
          ]
        ]
      },
      {
        "volume": 48255.07645351153,
        "bounds": [
          [
            1.9999999999999996,
            71.3,
            -138.0
          ],
          [
            113.0,
            77.3,
            -35.999999999999986
          ]
        ]
      },
      {
        "volume": 232926.6102179147,
        "bounds": [
          [
            6.0,
            -110.0,
            -4.440892098500626e-16
          ],
          [
            160.0,
            110.0,
            10.0
          ]
        ]
      }
    ],
    "volume": 650519.2256243165,
    "bounds": [
      [
        1.9999999999999996,
        -110.0,
        -138.0
      ],
      [
        160.0,
        110.0,
        10.0
      ]
    ]
  },
  "step_volume": 650519.2256242443,
  "step_fixed_volume": 650519.2256242454,
  "step_integration_error": 3.4313378957769596e-15,
  "problem": null,
  "assertions": []
}
```

### Individual assembly solids and interference

```json
{
  "expected": [
    {
      "name": "Support L",
      "volume": 104208.89154204,
      "bounds": [
        [
          9.65966337,
          -71,
          -120
        ],
        [
          140,
          -59,
          3.1
        ]
      ]
    },
    {
      "name": "Housing L",
      "volume": 56332.3397076,
      "bounds": [
        [
          2.0,
          -77.3,
          -138
        ],
        [
          113.0,
          -55.699999999999996,
          -36
        ]
      ]
    },
    {
      "name": "Cover L",
      "volume": 48255.07645349,
      "bounds": [
        [
          2.0,
          -58.7,
          -138
        ],
        [
          113.0,
          -52.7,
          -36
        ]
      ]
    },
    {
      "name": "Support R",
      "volume": 104208.89154204,
      "bounds": [
        [
          9.65966337,
          59,
          -120
        ],
        [
          140,
          71,
          3.1
        ]
      ]
    },
    {
      "name": "Housing R",
      "volume": 56332.3397076,
      "bounds": [
        [
          2.0,
          52.7,
          -138
        ],
        [
          113.0,
          74.30000000000001,
          -36
        ]
      ]
    },
    {
      "name": "Cover R",
      "volume": 48255.07645349,
      "bounds": [
        [
          2.0,
          71.3,
          -138
        ],
        [
          113.0,
          77.3,
          -36
        ]
      ]
    },
    {
      "name": "Tray",
      "volume": 232926.61021791,
      "bounds": [
        [
          6,
          -110,
          0
        ],
        [
          160,
          110,
          10
        ]
      ]
    }
  ],
  "native": [
    {
      "volume": 104208.89154206023,
      "bounds": [
        [
          9.659663370269374,
          -71.0,
          -120.0
        ],
        [
          140.0,
          -59.0,
          3.1
        ]
      ]
    },
    {
      "volume": 104208.89154206023,
      "bounds": [
        [
          9.659663370269374,
          59.0,
          -120.0
        ],
        [
          140.0,
          71.0,
          3.1
        ]
      ]
    },
    {
      "volume": 56332.33970762914,
      "bounds": [
        [
          1.9999999999999996,
          -77.3,
          -138.0
        ],
        [
          113.0,
          -55.699999999999996,
          -35.999999999999986
        ]
      ]
    },
    {
      "volume": 56332.33970762914,
      "bounds": [
        [
          1.9999999999999996,
          52.7,
          -138.0
        ],
        [
          113.0,
          74.30000000000001,
          -35.999999999999986
        ]
      ]
    },
    {
      "volume": 48255.07645351153,
      "bounds": [
        [
          1.9999999999999996,
          -58.70000000000001,
          -138.0
        ],
        [
          113.0,
          -52.7,
          -35.999999999999986
        ]
      ]
    },
    {
      "volume": 48255.07645351153,
      "bounds": [
        [
          1.9999999999999996,
          71.3,
          -138.0
        ],
        [
          113.0,
          77.3,
          -35.999999999999986
        ]
      ]
    },
    {
      "volume": 232926.6102179147,
      "bounds": [
        [
          6.0,
          -110.0,
          -4.440892098500626e-16
        ],
        [
          160.0,
          110.0,
          10.0
        ]
      ]
    }
  ],
  "step": [
    {
      "volume": 104208.89154203933,
      "bounds": [
        [
          9.659663370269,
          -71.0,
          -120.0
        ],
        [
          140.0,
          -59.0,
          3.1
        ]
      ]
    },
    {
      "volume": 104208.89154203933,
      "bounds": [
        [
          9.659663370269,
          59.0,
          -120.0
        ],
        [
          140.0,
          71.0,
          3.1
        ]
      ]
    },
    {
      "volume": 56332.3397076214,
      "bounds": [
        [
          1.9999999999999996,
          -77.3,
          -138.0
        ],
        [
          113.0,
          -55.699999999999996,
          -35.99999999999977
        ]
      ]
    },
    {
      "volume": 56332.33970762143,
      "bounds": [
        [
          1.9999999999999996,
          52.7,
          -138.0
        ],
        [
          113.0,
          74.30000000000001,
          -35.99999999999977
        ]
      ]
    },
    {
      "volume": 48255.07645350406,
      "bounds": [
        [
          1.9999999999999996,
          -58.70000000000071,
          -138.0
        ],
        [
          113.0,
          -52.7,
          -35.99999999999977
        ]
      ]
    },
    {
      "volume": 48255.07645350403,
      "bounds": [
        [
          1.9999999999999996,
          71.29999999999929,
          -138.0
        ],
        [
          113.0,
          77.3,
          -35.99999999999977
        ]
      ]
    },
    {
      "volume": 232926.61021791474,
      "bounds": [
        [
          6.0,
          -110.0,
          -1.4210854715202004e-14
        ],
        [
          160.0,
          110.0,
          10.0
        ]
      ]
    }
  ],
  "overlaps": [
    {
      "first": 1,
      "second": 2,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 3,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 4,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 5,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 6,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 7,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 3,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 4,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 5,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 6,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 7,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 4,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 5,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 6,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 7,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 5,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 6,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 7,
      "volume": 0.0
    },
    {
      "first": 5,
      "second": 6,
      "volume": 0.0
    },
    {
      "first": 5,
      "second": 7,
      "volume": 0.0
    },
    {
      "first": 6,
      "second": 7,
      "volume": 0.0
    }
  ]
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 650519.2256243165 / 650519.226 | PASS |
| travel_mm = 0 mm · [picture](mitcad/edit-01.png) | 650519.2256243165 / 650519.226 | PASS |
| travel_mm = 40 mm · [picture](mitcad/edit-02.png) | 650519.2256243165 / 650519.226 | PASS |
| travel_mm = 20 mm · [picture](mitcad/edit-03.png) | 650519.2256243165 / 650519.226 | PASS |

All local probe coordinates and expected values are in result.json.
