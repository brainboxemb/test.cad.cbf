# full-assembly-api-fixed

Complete printed square and original measured guide rail, at three travel positions.

Source: https://github.com/brainboxemb/catalog.cad.cbpf/tree/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/subassemblies/guide_rail_square/

```python
"""Complete guide rail square, api dovetail, including the measured rail."""
from cbf import (Anchor, Axis, Box, Component, Dovetail, Edges, Linear, Outline,
                 Parameter, Plane, Sketch, cadmath)
width_mm = 80
jaw_width_mm = 86
guide_spacing_mm = 38
rail_channel_offset_mm = 50.063
rail_slot_width_mm = 8.428
dovetail_clearance_mm = Parameter(0.35)
slide_travel_mm = Parameter(0)

# Preserve the original Ready datum and angled guide stations.
ready = 0.25-3*cadmath.sin(3)
left = ready-jaw_width_mm
center = 0.25-jaw_width_mm/2-3.25
stations = (center-guide_spacing_mm/2,center+guide_spacing_mm/2)


def polygon(points,radii=None):
    """Draw a closed section, rounding only the specified vertices."""
    radii = radii or {}
    path = Outline(*points[0])
    for i,point in enumerate(points[1:],1):
        path.line_to(*point,radius=radii.get(i))
    path.close(radius=radii.get(0))


def plate(right,z):
    """Keep the original 1 mm plan corner chamfers."""
    stock = Box(right-left,width_mm,12,anchor=Anchor.BOTTOM)
    return stock.chamfer(1,Edges.along(Axis.Z)).move(x=(left+right)/2,y=-width_mm/2,z=z)


def ribs(body,z,spans,cross):
    """Original transverse pockets and two tapered diagonal ribs."""
    count = cadmath.floor((width_mm-20)/10)+1
    first = -width_mm/2-(count-1)*5
    web = z+5
    for a,b in spans:
        with Sketch(Plane.YZ) as profile:
            polygon([(-2.5,0),(2.5,0),(3,-4.5),(3.5,-5),(3.5,-6),
                     (-3.5,-6),(-3.5,-5),(-3,-4.5)],{0:1,1:1})
        pocket = profile.extrude(b-a,centered=True).move(x=(a+b)/2,y=first,z=web)
        body = (body-pocket).pattern(pocket,Linear(count,y=10))
    a,b = cross
    run_x,run_y = b-a,width_mm-8
    length = cadmath.sqrt(run_x*run_x+run_y*run_y)
    angle = cadmath.atan(run_y/run_x)
    for direction in (-angle,angle):
        with Sketch(Plane.YZ) as profile:
            polygon([(-4,0.5),(4,0.5),(4,0),(2.5,0),(2,-4.5),(1.5,-5),
                     (-1.5,-5),(-2,-4.5),(-2.5,0),(-4,0)],{3:1,8:1})
        rib = profile.extrude(length,centered=True).rotate(z=direction)
        body = body+rib.move(x=(a+b)/2,y=-width_mm/2,z=web)
    return body


def locator_section(x0,x1,z):
    """The original chamfered locator outline on its horizontal section."""
    with Sketch(Plane.XY.offset(z)) as profile:
        polygon([(x0+1,-width_mm),(x1-1,-width_mm),(x1,-width_mm+1),
                 (x1,-1),(x1-1,0),(x0+1,0),(x0,-1),(x0,-width_mm+1)])
    return profile


def base_profile(groove,station,clearance=0.35):
    """The original unequal shoulder/foot radii and separate groove entrance."""
    depth = 5+(0.4 if groove else 0)
    neck = 6+(clearance if groove else 0)
    foot = neck+(depth-1)*0.6
    with Sketch(Plane.XZ) as profile:
        path = (Outline(-foot,-depth).line_to(foot,-depth,radius=0.8,name="foot")
                .line_to(neck,-1,radius=0.6,name="flank-right"))
        if groove:
            outer = neck+0.5
            diagonal = 0.5/2**0.5
            (path.line_to(neck,-0.5,name="neck-right")
             .arc_to(outer,0,through=(outer-diagonal,-0.5+diagonal))
             .line_to(outer,1).line_to(-outer,1).line_to(-outer,0)
             .arc_to(-neck,-0.5,through=(-outer+diagonal,-0.5+diagonal))
             .line_to(-neck,-1,radius=0.6,name="neck-left"))
        else:
            (path.line_to(neck,1,name="neck-right").line_to(-neck,1)
             .line_to(-neck,-1,radius=0.6,name="neck-left"))
        path.close(radius=0.8,name="flank-left")
    return profile.extrude(width_mm+10,centered=True).rotate(z=-3).move(x=station,y=-width_mm/2)


def key_envelope(station):
    """Retain the original square end faces and both 1.5 mm foot lead-ins."""
    rear,front = -width_mm+3,-3
    with Sketch(Plane.YZ.offset(station)) as profile:
        (Outline(rear,-3.5).line_to(rear+1.5,-5)
         .line_to(front-1.5,-5).line_to(front,-3.5)
         .line_to(front,2,name="front").line_to(rear,2).close(name="rear"))
    return profile.extrude(jaw_width_mm,centered=True)

def build_base():
    """Full original fixed square, reinforcement, angled guides and locator."""
    loc_left = rail_channel_offset_mm+0.25
    loc_neck = loc_left+2.156
    loc_right = loc_left+1.906+rail_slot_width_mm-0.428
    right = loc_right+39.781
    a,b = stations
    spans = ((left+4,a-13),(a+13,b-13),(b+13,loc_left-4.313),
             (loc_right+4.781,right-4))
    body = ribs(plate(right,-12),-12,spans,spans[2])
    for station in stations:
        slide = Dovetail(16.8,5.25,clearance=dovetail_clearance_mm,
                         angle=cadmath.atan(1/0.6),neck=1.25,radius=0.6)
        groove = slide.groove(width_mm+10).rotate(z=-93).move(x=station,y=-width_mm/2)
        body = body-groove
    body = body+locator_section(loc_neck,loc_right,-1).extrude(3.1)
    body = body+locator_section(loc_neck,loc_right,2.1).loft(
        locator_section(loc_left,loc_right,4.256))
    return body+locator_section(loc_left,loc_right,4.256).extrude(3.544)


def build_jaw():
    """Complete sliding jaw, ribbed underside and both clipped keys."""
    a,b = stations
    spans = ((left+4,a-10),(a+10,b-10),(b+10,ready-8))
    body = ribs(plate(ready,0.25),0.25,spans,spans[1])
    for station in stations:
        slide = Dovetail(16.8,5.25,clearance=0.35,
                         angle=cadmath.atan(1/0.6),neck=1.25,radius=0.6)
        key = slide.rail(width_mm+10).rotate(x=180,z=-93).move(x=station,y=-width_mm/2,z=0.25)
        envelope = key_envelope(station)
        clipped = key & envelope
        # The API has one grouped side face; this candidate omits the
        # four small end-side chamfers. The original model retains them.
        body = body+clipped
    return body

# Fixed measured FS 1400/2 cross-section from the original catalog.
FESTOOL_POINTS = (
    (0.000, 0.000),
    (16.052, 0.000),
    (16.052, 1.600),
    (48.207, 1.600),
    (48.207, 0.000),
    (51.969, 0.000),
    (51.969, 1.900),
    (50.063, 1.900),
    (50.063, 8.600),
    (62.303, 8.600),
    (62.303, 1.900),
    (60.397, 1.900),
    (60.397, 0.000),
    (64.159, 0.000),
    (64.159, 1.600),
    (85.228, 1.600),
    (85.228, 1.000),
    (87.084, 1.000),
    (87.084, 1.600),
    (165.941, 1.600),
    (167.144, 0.400),
    (167.144, 2.050),
    (184.200, 2.050),
    (184.200, 3.900),
    (153.099, 3.900),
    (153.099, 3.100),
    (140.909, 3.100),
    (140.909, 3.900),
    (129.572, 3.900),
    (129.572, 3.650),
    (117.382, 3.650),
    (117.382, 3.900),
    (112.517, 3.900),
    (112.517, 3.650),
    (75.245, 3.650),
    (75.245, 3.900),
    (63.708, 3.900),
    (63.708, 5.900),
    (64.209, 5.900),
    (64.209, 10.500),
    (48.157, 10.500),
    (48.157, 5.900),
    (48.658, 5.900),
    (48.658, 3.900),
    (35.265, 3.900),
    (35.265, 3.100),
    (23.075, 3.100),
    (23.075, 3.900),
    (16.052, 3.900),
    (16.052, 10.500),
    (12.290, 10.500),
    (12.290, 8.600),
    (14.447, 8.600),
    (14.447, 1.900),
    (1.605, 1.900),
    (1.605, 8.600),
    (3.762, 8.600),
    (3.762, 10.500),
    (0.000, 10.500),
)


def build_reference_rail():
    """Extrude the measured 59-vertex rail section at its original placement."""
    with Sketch(Plane.XZ) as section:
        polygon(FESTOOL_POINTS)
    return section.extrude(300,centered=True).move(x=0.25,y=70)


with Component("Guide Rail Square") as model:
    with Component("Square Base"):
        build_base()
    with Component("Sliding Jaw") as jaw:
        build_jaw()
    jaw.move(x=-slide_travel_mm*cadmath.sin(3),y=-slide_travel_mm*cadmath.cos(3))
    with Component("Reference Guide Rail"):
        build_reference_rail()
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 374548.8838906678,
    "bounds": [
      [
        -85.90700786872883,
        -80,
        -12
      ],
      [
        184.45,
        220,
        12.25
      ]
    ],
    "solids": 3,
    "error": null,
    "parts": [
      {
        "name": "Square Base",
        "volume": 152371.1680881663,
        "bounds": [
          [
            -85.90700786872883,
            -80,
            -12
          ],
          [
            100.0,
            0,
            7.8
          ]
        ]
      },
      {
        "name": "Sliding Jaw",
        "volume": 88145.60580250152,
        "bounds": [
          [
            -85.90700786872883,
            -80.0,
            -5
          ],
          [
            0.09299213127116851,
            0.0,
            12.25
          ]
        ]
      },
      {
        "name": "Reference Guide Rail",
        "volume": 134032.11,
        "bounds": [
          [
            0.25,
            -80,
            0
          ],
          [
            184.45,
            220,
            10.5
          ]
        ]
      }
    ]
  },
  "measured": {
    "solids": 3,
    "parts": [
      {
        "volume": 152371.1680881457,
        "bounds": [
          [
            -85.907007868728,
            -80.00000000000003,
            -12.0
          ],
          [
            100.00000000000084,
            1.4210854715202004e-14,
            7.800000000000001
          ]
        ]
      },
      {
        "volume": 88145.60580224032,
        "bounds": [
          [
            -85.907007868729,
            -80.0,
            -5.000000000000001
          ],
          [
            0.09299213127100359,
            0.0,
            12.25
          ]
        ]
      },
      {
        "volume": 134032.11,
        "bounds": [
          [
            0.25,
            -80.0,
            0.0
          ],
          [
            184.45,
            220.0,
            10.5
          ]
        ]
      }
    ],
    "volume": 374548.883890386,
    "bounds": [
      [
        -85.907007868729,
        -80.00000000000003,
        -12.0
      ],
      [
        184.45,
        220.0,
        12.25
      ]
    ]
  },
  "step_volume": 374548.88389134966,
  "step_fixed_volume": 374548.88389329484,
  "step_integration_error": 8.619193317358177e-13,
  "problem": null,
  "assertions": []
}
```

### Individual assembly solids and interference

```json
{
  "expected": [
    {
      "name": "Square Base",
      "volume": 152371.1680881663,
      "bounds": [
        [
          -85.90700786872883,
          -80,
          -12
        ],
        [
          100.0,
          0,
          7.8
        ]
      ]
    },
    {
      "name": "Sliding Jaw",
      "volume": 88145.60580250152,
      "bounds": [
        [
          -85.90700786872883,
          -80.0,
          -5
        ],
        [
          0.09299213127116851,
          0.0,
          12.25
        ]
      ]
    },
    {
      "name": "Reference Guide Rail",
      "volume": 134032.11,
      "bounds": [
        [
          0.25,
          -80,
          0
        ],
        [
          184.45,
          220,
          10.5
        ]
      ]
    }
  ],
  "native": [
    {
      "volume": 152371.1680881457,
      "bounds": [
        [
          -85.907007868728,
          -80.00000000000003,
          -12.0
        ],
        [
          100.00000000000084,
          1.4210854715202004e-14,
          7.800000000000001
        ]
      ]
    },
    {
      "volume": 88145.60580224032,
      "bounds": [
        [
          -85.907007868729,
          -80.0,
          -5.000000000000001
        ],
        [
          0.09299213127100359,
          0.0,
          12.25
        ]
      ]
    },
    {
      "volume": 134032.11,
      "bounds": [
        [
          0.25,
          -80.0,
          0.0
        ],
        [
          184.45,
          220.0,
          10.5
        ]
      ]
    }
  ],
  "step": [
    {
      "volume": 152371.1680887043,
      "bounds": [
        [
          -85.907007868728,
          -80.00000000000016,
          -12.000000000000016
        ],
        [
          100.00000000000084,
          1.4432899320127035e-14,
          7.800000000000001
        ]
      ]
    },
    {
      "volume": 88145.60580264521,
      "bounds": [
        [
          -85.907007868729,
          -80.0,
          -5.0
        ],
        [
          0.09299213127101247,
          0.0,
          12.25
        ]
      ]
    },
    {
      "volume": 134032.11000000013,
      "bounds": [
        [
          0.25,
          -80.0,
          0.0
        ],
        [
          184.45,
          220.0,
          10.5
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
      "first": 2,
      "second": 3,
      "volume": 0.0
    }
  ]
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 374548.883890386 / 374548.884 | PASS |
| slide_travel_mm = -3 mm · [picture](solidcraft/edit-01.png) | 374548.883890386 / 374548.884 | PASS |
| slide_travel_mm = 20 mm · [picture](solidcraft/edit-02.png) | 374548.883890386 / 374548.884 | PASS |
| slide_travel_mm = 0 mm · [picture](solidcraft/edit-03.png) | 374548.883890386 / 374548.884 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 374548.8838906678,
    "bounds": [
      [
        -85.90700786872883,
        -80,
        -12
      ],
      [
        184.45,
        220,
        12.25
      ]
    ],
    "solids": 3,
    "error": null,
    "parts": [
      {
        "name": "Square Base",
        "volume": 152371.1680881663,
        "bounds": [
          [
            -85.90700786872883,
            -80,
            -12
          ],
          [
            100.0,
            0,
            7.8
          ]
        ]
      },
      {
        "name": "Sliding Jaw",
        "volume": 88145.60580250152,
        "bounds": [
          [
            -85.90700786872883,
            -80.0,
            -5
          ],
          [
            0.09299213127116851,
            0.0,
            12.25
          ]
        ]
      },
      {
        "name": "Reference Guide Rail",
        "volume": 134032.11,
        "bounds": [
          [
            0.25,
            -80,
            0
          ],
          [
            184.45,
            220,
            10.5
          ]
        ]
      }
    ]
  },
  "measured": {
    "solids": 3,
    "parts": [
      {
        "volume": 152371.16808816834,
        "bounds": [
          [
            -85.90700786872841,
            -80.0000001,
            -12.0000001
          ],
          [
            100.00000000000043,
            1.000000004440892e-07,
            7.800000000000001
          ]
        ]
      },
      {
        "volume": 88145.60580233816,
        "bounds": [
          [
            -85.90700786872901,
            -80.0,
            -5.0
          ],
          [
            0.09299213127098938,
            0.0,
            12.25
          ]
        ]
      },
      {
        "volume": 134032.11,
        "bounds": [
          [
            0.25,
            -80.0,
            0.0
          ],
          [
            184.45,
            220.0,
            10.5
          ]
        ]
      }
    ],
    "volume": 374548.88389050646,
    "bounds": [
      [
        -85.90700786872901,
        -80.0000001,
        -12.0000001
      ],
      [
        184.45,
        220.0,
        12.25
      ]
    ]
  },
  "step_volume": 374548.8838924674,
  "step_fixed_volume": 374548.8838924669,
  "step_integration_error": 1.799436354175321e-13,
  "problem": null,
  "assertions": []
}
```

### Individual assembly solids and interference

```json
{
  "expected": [
    {
      "name": "Square Base",
      "volume": 152371.1680881663,
      "bounds": [
        [
          -85.90700786872883,
          -80,
          -12
        ],
        [
          100.0,
          0,
          7.8
        ]
      ]
    },
    {
      "name": "Sliding Jaw",
      "volume": 88145.60580250152,
      "bounds": [
        [
          -85.90700786872883,
          -80.0,
          -5
        ],
        [
          0.09299213127116851,
          0.0,
          12.25
        ]
      ]
    },
    {
      "name": "Reference Guide Rail",
      "volume": 134032.11,
      "bounds": [
        [
          0.25,
          -80,
          0
        ],
        [
          184.45,
          220,
          10.5
        ]
      ]
    }
  ],
  "native": [
    {
      "volume": 152371.16808816834,
      "bounds": [
        [
          -85.90700786872841,
          -80.0000001,
          -12.0000001
        ],
        [
          100.00000000000043,
          1.000000004440892e-07,
          7.800000000000001
        ]
      ]
    },
    {
      "volume": 88145.60580233816,
      "bounds": [
        [
          -85.90700786872901,
          -80.0,
          -5.0
        ],
        [
          0.09299213127098938,
          0.0,
          12.25
        ]
      ]
    },
    {
      "volume": 134032.11,
      "bounds": [
        [
          0.25,
          -80.0,
          0.0
        ],
        [
          184.45,
          220.0,
          10.5
        ]
      ]
    }
  ],
  "step": [
    {
      "volume": 152371.1680862576,
      "bounds": [
        [
          -85.90700786872,
          -80.0000001,
          -12.0000001
        ],
        [
          100.0,
          1.000000004440892e-07,
          7.8000001
        ]
      ]
    },
    {
      "volume": 88145.60580621126,
      "bounds": [
        [
          -85.90700786872,
          -80.00000000000449,
          -5.0
        ],
        [
          0.09299213127549422,
          0.0,
          12.25
        ]
      ]
    },
    {
      "volume": 134032.1099999986,
      "bounds": [
        [
          0.25,
          -80.0,
          0.0
        ],
        [
          184.45,
          220.0,
          10.5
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
      "first": 2,
      "second": 3,
      "volume": 0.0
    }
  ]
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 374548.88389050646 / 374548.884 | PASS |
| slide_travel_mm = -3 mm · [picture](mitcad/edit-01.png) | 374548.88389050646 / 374548.884 | PASS |
| slide_travel_mm = 20 mm · [picture](mitcad/edit-02.png) | 374548.88389050646 / 374548.884 | PASS |
| slide_travel_mm = 0 mm · [picture](mitcad/edit-03.png) | 374548.88389050646 / 374548.884 | PASS |

All local probe coordinates and expected values are in result.json.
