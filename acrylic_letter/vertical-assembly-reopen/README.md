# vertical-assembly-reopen

Save and reopen the complete assembly, edit one original parameter in the reopened document, then save and reopen the changed assembly.

Source: https://github.com/brainboxemb/catalog.cad.cbpf/tree/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/components/acrylic_letter_clamp

```python
"""Original seven-solid inward-insertion clamp with linked rail and jaw occurrences."""
from cbf import Box, Component, Edges, Outline, Parameter, Plane, Rectangle, Sketch, Text

side_wall_mm = Parameter(5)
fillet_radius_mm = Parameter(0.2)
dovetail_side_clearance_mm = Parameter(0.24)

def build_rail():
    mouth = 30.2 + side_wall_mm

    def outline(points):
        """Draw a closed planar polygon in the current sketch."""
        path = Outline(*points[0])
        for point in points[1:]:
            path.line_to(*point)
        path.close()


    with Sketch(Plane.XZ) as profile:
        outline([(mouth,-3.2),(27,-3.2),(26,-1.7),(26,-0.2),(30.2,-0.2),
                 (30.2,10),(24,10),(24,13),(30.2,13),(30.2,13.5),(mouth,13.5)])
    blank = profile.extrude(56, centered=True)

    with Sketch(Plane.XY.offset(-4.2)) as openings:
        Rectangle(90,12)
        Rectangle(90,18).at(y=-23)
        Rectangle(90,18).at(y=23)
    pads = openings.extrude(6)
    rail = blank - pads

    # The inner entry stops 1 mm short of the outer rail wall.
    with Sketch(Plane.YZ.offset(23)) as entries:
        for y in (-20,0,20):
            outline([(y-5.88,4.8),(y+5.88,4.8),(y+2,14.5),(y-2,14.5)])
    entry = entries.extrude(mouth-1-23)
    rail = rail - entry

    # A second slot exposes the tooth above the small lower stop.
    half = 2.4 + (13.5-6.2)*0.4
    with Sketch(Plane.YZ.offset(mouth-1)) as outer_slots:
        for y in (-20,0,20):
            outline([(y-half,6.2),(y+half,6.2),(y+2,14.5),(y-2,14.5)])
    visible = outer_slots.extrude(2)
    rail = rail - visible

    with Sketch(Plane.XY.offset(9.8)) as bridge_slots:
        for y in (-10,10):
            outline([(23.6,y-3.2),(29,y-4.76),(29,y+4.76),(23.6,y+3.2)])
    bridge_tool = bridge_slots.extrude(3.4)
    rail = rail - bridge_tool

    # Collect all surviving source-face boundaries in one native fillet.
    return rail.fillet(
        fillet_radius_mm,
        Edges.around(blank.side), Edges.around(blank.top), Edges.around(blank.bottom),
        Edges.around(pads.side), Edges.around(pads.top),
        Edges.around(entry.side), Edges.around(entry.top),
        Edges.around(visible.side), Edges.around(bridge_tool.side),
    )

def build_jaw():
    mouth = 30.2 + side_wall_mm
    neck = 2.4 - dovetail_side_clearance_mm
    foot = neck + 8.5*0.4
    top = neck - 0.7*0.4

    def outline(points):
        """Draw a closed planar polygon in the current sketch."""
        path = Outline(*points[0])
        for point in points[1:]:
            path.line_to(*point)
        path.close()


    with Sketch(Plane.XZ) as profile:
        outline([(30.2,13.7),(mouth,13.7),(mouth,18.2),(28,18.2),
                 (28,16.2),(30.2,16.2)])
    blank = profile.extrude(54, centered=True)
    jaw = blank
    teeth = []
    for y in (-20,0,20):
        with Sketch(Plane.YZ.offset(30.2)) as tooth_profile:
            outline([(y-foot,5),(y+foot,5),(y+top,14.2),(y-top,14.2)])
        tooth = tooth_profile.extrude(side_wall_mm)
        teeth.append(tooth)
        jaw = jaw + tooth

    with Sketch(Plane.XZ) as notch:
        outline([(mouth-1.2,4),(mouth+1,4),(mouth+1,6.4),(mouth-1.2,6.4)])
    notch_tool = notch.extrude(58, centered=True)
    jaw = jaw - notch_tool

    return jaw.fillet(
        fillet_radius_mm,
        Edges.around(blank.side), Edges.around(blank.top), Edges.around(blank.bottom),
        *(Edges.around(tooth.side) for tooth in teeth),
        Edges.around(notch_tool.side),
    )

def build_bridge():
    def outline(points):
        """Draw a closed planar polygon in the current sketch."""
        path = Outline(*points[0])
        for point in points[1:]:
            path.line_to(*point)
        path.close()


    tip = 3 * 2**0.5
    quadrant = [(tip,0),(10,7),(23.8,7),(28.8,5.5),(28.8,14.5),
                (23.8,13),(10,13),(0,tip)]
    upper = quadrant + [(-x,y) for x,y in reversed(quadrant[:-1])]
    points = upper + [(x,-y) for x,y in reversed(upper[1:-1])]

    with Sketch(Plane.XY.offset(10)) as profile:
        outline(points)
    bridge = profile.extrude(3)
    return bridge.fillet(fillet_radius_mm, Edges.around(bridge.side),
                          Edges.around(bridge.top), Edges.around(bridge.bottom))

with Component("Vertical Side Dovetail Clamp") as model:
    with Component("Rail", color="#50545B") as rail:
        build_rail()
    rail.copy().rotate(z=180)
    with Component("Center Bridge", color="#737A82"):
        build_bridge()
    with Component("Jaw", color="#287CBA") as jaw:
        build_jaw()
    jaw.copy().rotate(z=180)
    with Component("Wooden Slat", color="#C79B65"):
        Box(60,100,10).at(z=5)
    with Component("Acrylic Character", color="#D8E9F0"):
        with Sketch(Plane.XY.offset(13)) as profile:
            Text("H",height=60,font="DejaVu Sans",bold=True).rotate(90)
        profile.extrude(3)
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 79925.44122922997,
    "bounds": [
      [
        -35.2,
        -50,
        -3.2
      ],
      [
        35.2,
        50,
        18.2
      ]
    ],
    "solids": 7,
    "error": null,
    "parts": [
      {
        "name": "Right Rail",
        "volume": 3268.7691881040464,
        "bounds": [
          [
            24,
            -28,
            -3.2
          ],
          [
            35.2,
            28,
            13.5
          ]
        ]
      },
      {
        "name": "Left Rail",
        "volume": 3268.7691881040464,
        "bounds": [
          [
            -35.2,
            -28,
            -3.2
          ],
          [
            -24,
            28,
            13.5
          ]
        ]
      },
      {
        "name": "Center Bridge",
        "volume": 2231.2980102630822,
        "bounds": [
          [
            -28.8,
            -14.431193869821788,
            10
          ],
          [
            28.8,
            14.431193869821788,
            13
          ]
        ]
      },
      {
        "name": "Right Jaw",
        "volume": 2392.8860397745066,
        "bounds": [
          [
            28,
            -27,
            5
          ],
          [
            35.2,
            27,
            18.2
          ]
        ]
      },
      {
        "name": "Left Jaw",
        "volume": 2392.8860397745066,
        "bounds": [
          [
            -35.2,
            -27,
            5
          ],
          [
            -28,
            27,
            18.2
          ]
        ]
      },
      {
        "name": "Wooden Slat",
        "volume": 60000,
        "bounds": [
          [
            -30,
            -50,
            0
          ],
          [
            30,
            50,
            10
          ]
        ]
      },
      {
        "name": "Acrylic Character",
        "volume": 6370.832763209781,
        "bounds": [
          [
            -30,
            -26.885465505693237,
            13
          ],
          [
            30,
            26.885465505693237,
            16
          ]
        ]
      }
    ]
  },
  "measured": {
    "solids": 7,
    "parts": [
      {
        "volume": 3268.7690973547133,
        "bounds": [
          [
            24.0,
            -28.000000000000004,
            -3.2000000000000006
          ],
          [
            35.20000000000001,
            28.0,
            13.500000000000004
          ]
        ]
      },
      {
        "volume": 3268.7690973547133,
        "bounds": [
          [
            -35.20000000000001,
            -28.0,
            -3.2000000000000006
          ],
          [
            -24.0,
            28.000000000000004,
            13.500000000000004
          ]
        ]
      },
      {
        "volume": 2231.2980102423617,
        "bounds": [
          [
            -28.8,
            -14.43119386982179,
            9.999999999999998
          ],
          [
            28.8,
            14.43119386982179,
            13.0
          ]
        ]
      },
      {
        "volume": 2392.885972610915,
        "bounds": [
          [
            28.0,
            -27.0,
            4.999999999999997
          ],
          [
            35.20000000000001,
            27.0,
            18.200000000000003
          ]
        ]
      },
      {
        "volume": 2392.885972610915,
        "bounds": [
          [
            -35.20000000000001,
            -27.0,
            4.999999999999997
          ],
          [
            -28.0,
            27.0,
            18.200000000000003
          ]
        ]
      },
      {
        "volume": 60000.0,
        "bounds": [
          [
            -30.0,
            -50.0,
            0.0
          ],
          [
            30.0,
            50.0,
            10.0
          ]
        ]
      },
      {
        "volume": 6370.832763209783,
        "bounds": [
          [
            -30.000000000000004,
            -26.885465505693233,
            13.0
          ],
          [
            30.0,
            26.885465505693244,
            16.0
          ]
        ]
      }
    ],
    "volume": 79925.4409133834,
    "bounds": [
      [
        -35.20000000000001,
        -50.0,
        -3.2000000000000006
      ],
      [
        35.20000000000001,
        50.0,
        18.200000000000003
      ]
    ]
  },
  "step_volume": 79925.44085397235,
  "step_fixed_volume": 79925.43967877958,
  "step_integration_error": 6.897920844460934e-10,
  "problem": null,
  "assertions": []
}
```

### Individual assembly solids and interference

```json
{
  "expected": [
    {
      "name": "Right Rail",
      "volume": 3268.7691881040464,
      "bounds": [
        [
          24,
          -28,
          -3.2
        ],
        [
          35.2,
          28,
          13.5
        ]
      ]
    },
    {
      "name": "Left Rail",
      "volume": 3268.7691881040464,
      "bounds": [
        [
          -35.2,
          -28,
          -3.2
        ],
        [
          -24,
          28,
          13.5
        ]
      ]
    },
    {
      "name": "Center Bridge",
      "volume": 2231.2980102630822,
      "bounds": [
        [
          -28.8,
          -14.431193869821788,
          10
        ],
        [
          28.8,
          14.431193869821788,
          13
        ]
      ]
    },
    {
      "name": "Right Jaw",
      "volume": 2392.8860397745066,
      "bounds": [
        [
          28,
          -27,
          5
        ],
        [
          35.2,
          27,
          18.2
        ]
      ]
    },
    {
      "name": "Left Jaw",
      "volume": 2392.8860397745066,
      "bounds": [
        [
          -35.2,
          -27,
          5
        ],
        [
          -28,
          27,
          18.2
        ]
      ]
    },
    {
      "name": "Wooden Slat",
      "volume": 60000,
      "bounds": [
        [
          -30,
          -50,
          0
        ],
        [
          30,
          50,
          10
        ]
      ]
    },
    {
      "name": "Acrylic Character",
      "volume": 6370.832763209781,
      "bounds": [
        [
          -30,
          -26.885465505693237,
          13
        ],
        [
          30,
          26.885465505693237,
          16
        ]
      ]
    }
  ],
  "native": [
    {
      "volume": 3268.7690973547133,
      "bounds": [
        [
          24.0,
          -28.000000000000004,
          -3.2000000000000006
        ],
        [
          35.20000000000001,
          28.0,
          13.500000000000004
        ]
      ]
    },
    {
      "volume": 3268.7690973547133,
      "bounds": [
        [
          -35.20000000000001,
          -28.0,
          -3.2000000000000006
        ],
        [
          -24.0,
          28.000000000000004,
          13.500000000000004
        ]
      ]
    },
    {
      "volume": 2231.2980102423617,
      "bounds": [
        [
          -28.8,
          -14.43119386982179,
          9.999999999999998
        ],
        [
          28.8,
          14.43119386982179,
          13.0
        ]
      ]
    },
    {
      "volume": 2392.885972610915,
      "bounds": [
        [
          28.0,
          -27.0,
          4.999999999999997
        ],
        [
          35.20000000000001,
          27.0,
          18.200000000000003
        ]
      ]
    },
    {
      "volume": 2392.885972610915,
      "bounds": [
        [
          -35.20000000000001,
          -27.0,
          4.999999999999997
        ],
        [
          -28.0,
          27.0,
          18.200000000000003
        ]
      ]
    },
    {
      "volume": 60000.0,
      "bounds": [
        [
          -30.0,
          -50.0,
          0.0
        ],
        [
          30.0,
          50.0,
          10.0
        ]
      ]
    },
    {
      "volume": 6370.832763209783,
      "bounds": [
        [
          -30.000000000000004,
          -26.885465505693233,
          13.0
        ],
        [
          30.0,
          26.885465505693244,
          16.0
        ]
      ]
    }
  ],
  "step": [
    {
      "volume": 3268.7690626107365,
      "bounds": [
        [
          23.99999989999998,
          -28.000000100000012,
          -3.200000100000002
        ],
        [
          35.200000100000025,
          28.000000100000015,
          13.500000100000005
        ]
      ]
    },
    {
      "volume": 3268.7690626107365,
      "bounds": [
        [
          -35.200000100000025,
          -28.000000100000015,
          -3.200000100000002
        ],
        [
          -23.99999989999998,
          28.000000100000012,
          13.500000100000005
        ]
      ]
    },
    {
      "volume": 2231.2980102423685,
      "bounds": [
        [
          -28.80000010000001,
          -14.431193969821793,
          9.999999899999995
        ],
        [
          28.80000010000001,
          14.431193969821793,
          13.000000100000003
        ]
      ]
    },
    {
      "volume": 2392.8859776493664,
      "bounds": [
        [
          27.999999899999988,
          -27.00000010000001,
          4.999999899999998
        ],
        [
          35.200000100000025,
          27.00000010000001,
          18.20000010000001
        ]
      ]
    },
    {
      "volume": 2392.8859776493664,
      "bounds": [
        [
          -35.200000100000025,
          -27.00000010000001,
          4.999999899999998
        ],
        [
          -27.999999899999988,
          27.00000010000001,
          18.20000010000001
        ]
      ]
    },
    {
      "volume": 60000.0,
      "bounds": [
        [
          -30.0,
          -50.0,
          0.0
        ],
        [
          30.0,
          50.0,
          10.0
        ]
      ]
    },
    {
      "volume": 6370.832763209781,
      "bounds": [
        [
          -30.000000000000004,
          -26.885465505693233,
          13.0
        ],
        [
          30.0,
          26.885465505693244,
          16.0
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
| As built | 79925.4409133834 / 79925.441 | PASS |
| side_wall_mm = 6 mm · [picture](solidcraft/edit-01.png) | 81848.29556941727 / 81848.296 | PASS |

All local probe coordinates and expected values are in result.json.

### Native save and reopen

```json
[
  {
    "state": "nominal-reopened",
    "file": "nominal-reopened.sc",
    "bytes": 602479,
    "measured": {
      "solids": 7,
      "parts": [
        {
          "volume": 3268.7690973547133,
          "bounds": [
            [
              24.0,
              -28.000000000000004,
              -3.2000000000000006
            ],
            [
              35.20000000000001,
              28.0,
              13.500000000000004
            ]
          ]
        },
        {
          "volume": 3268.7690973547133,
          "bounds": [
            [
              -35.20000000000001,
              -28.0,
              -3.2000000000000006
            ],
            [
              -24.0,
              28.000000000000004,
              13.500000000000004
            ]
          ]
        },
        {
          "volume": 2231.2980102423617,
          "bounds": [
            [
              -28.8,
              -14.43119386982179,
              9.999999999999998
            ],
            [
              28.8,
              14.43119386982179,
              13.0
            ]
          ]
        },
        {
          "volume": 2392.885972610915,
          "bounds": [
            [
              28.0,
              -27.0,
              4.999999999999997
            ],
            [
              35.20000000000001,
              27.0,
              18.200000000000003
            ]
          ]
        },
        {
          "volume": 2392.885972610915,
          "bounds": [
            [
              -35.20000000000001,
              -27.0,
              4.999999999999997
            ],
            [
              -28.0,
              27.0,
              18.200000000000003
            ]
          ]
        },
        {
          "volume": 60000.0,
          "bounds": [
            [
              -30.0,
              -50.0,
              0.0
            ],
            [
              30.0,
              50.0,
              10.0
            ]
          ]
        },
        {
          "volume": 6370.832763209783,
          "bounds": [
            [
              -30.000000000000004,
              -26.885465505693233,
              13.0
            ],
            [
              30.0,
              26.885465505693244,
              16.0
            ]
          ]
        }
      ],
      "volume": 79925.4409133834,
      "bounds": [
        [
          -35.20000000000001,
          -50.0,
          -3.2000000000000006
        ],
        [
          35.20000000000001,
          50.0,
          18.200000000000003
        ]
      ]
    },
    "step_volume": 79925.44085397235,
    "step_fixed_volume": 79925.43967877958,
    "step_integration_error": 6.897920844460934e-10,
    "step_solids": 7,
    "points": [
      {
        "point": [
          0,
          0,
          5
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0,
          0,
          14.5
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0,
          0,
          11.5
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          29,
          0,
          17
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -29,
          0,
          17
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0,
          0,
          17
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          0,
          51,
          5
        ],
        "expected": false,
        "actual": false
      }
    ],
    "step_parts": [
      {
        "volume": 3268.7690626107365,
        "bounds": [
          [
            23.99999989999998,
            -28.000000100000012,
            -3.200000100000002
          ],
          [
            35.200000100000025,
            28.000000100000015,
            13.500000100000005
          ]
        ]
      },
      {
        "volume": 3268.7690626107365,
        "bounds": [
          [
            -35.200000100000025,
            -28.000000100000015,
            -3.200000100000002
          ],
          [
            -23.99999989999998,
            28.000000100000012,
            13.500000100000005
          ]
        ]
      },
      {
        "volume": 2231.2980102423685,
        "bounds": [
          [
            -28.80000010000001,
            -14.431193969821793,
            9.999999899999995
          ],
          [
            28.80000010000001,
            14.431193969821793,
            13.000000100000003
          ]
        ]
      },
      {
        "volume": 2392.8859776493664,
        "bounds": [
          [
            27.999999899999988,
            -27.00000010000001,
            4.999999899999998
          ],
          [
            35.200000100000025,
            27.00000010000001,
            18.20000010000001
          ]
        ]
      },
      {
        "volume": 2392.8859776493664,
        "bounds": [
          [
            -35.200000100000025,
            -27.00000010000001,
            4.999999899999998
          ],
          [
            -27.999999899999988,
            27.00000010000001,
            18.20000010000001
          ]
        ]
      },
      {
        "volume": 60000.0,
        "bounds": [
          [
            -30.0,
            -50.0,
            0.0
          ],
          [
            30.0,
            50.0,
            10.0
          ]
        ]
      },
      {
        "volume": 6370.832763209781,
        "bounds": [
          [
            -30.000000000000004,
            -26.885465505693233,
            13.0
          ],
          [
            30.0,
            26.885465505693244,
            16.0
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
    ],
    "errors": [],
    "native_structure": {
      "format": "solidcraft/107",
      "root_id": 0,
      "components": [
        {
          "id": 1,
          "name": "Vertical Side Dovetail Clamp"
        },
        {
          "id": 3,
          "name": "Rail"
        },
        {
          "id": 18,
          "name": "Center Bridge"
        },
        {
          "id": 23,
          "name": "Jaw"
        },
        {
          "id": 39,
          "name": "Wooden Slat"
        },
        {
          "id": 42,
          "name": "Acrylic Character"
        }
      ],
      "occurrences": [
        {
          "id": 2,
          "component": 1,
          "parent": 0,
          "transform": [
            [
              1.0,
              0.0,
              0.0,
              0.0
            ],
            [
              0.0,
              1.0,
              0.0,
              0.0
            ],
            [
              0.0,
              0.0,
              1.0,
              0.0
            ]
          ]
        },
        {
          "id": 4,
          "component": 3,
          "parent": 1,
          "transform": [
            [
              1.0,
              0.0,
              0.0,
              0.0
            ],
            [
              0.0,
              1.0,
              0.0,
              0.0
            ],
            [
              0.0,
              0.0,
              1.0,
              0.0
            ]
          ]
        },
        {
          "id": 17,
          "component": 3,
          "parent": 1,
          "transform": [
            [
              -1.0,
              0.0,
              0.0,
              0.0
            ],
            [
              0.0,
              -1.0,
              0.0,
              0.0
            ],
            [
              0.0,
              0.0,
              1.0,
              0.0
            ]
          ]
        },
        {
          "id": 19,
          "component": 18,
          "parent": 1,
          "transform": [
            [
              1.0,
              0.0,
              0.0,
              0.0
            ],
            [
              0.0,
              1.0,
              0.0,
              0.0
            ],
            [
              0.0,
              0.0,
              1.0,
              0.0
            ]
          ]
        },
        {
          "id": 24,
          "component": 23,
          "parent": 1,
          "transform": [
            [
              1.0,
              0.0,
              0.0,
              0.0
            ],
            [
              0.0,
              1.0,
              0.0,
              0.0
            ],
            [
              0.0,
              0.0,
              1.0,
              0.0
            ]
          ]
        },
        {
          "id": 38,
          "component": 23,
          "parent": 1,
          "transform": [
            [
              -1.0,
              0.0,
              0.0,
              0.0
            ],
            [
              0.0,
              -1.0,
              0.0,
              0.0
            ],
            [
              0.0,
              0.0,
              1.0,
              0.0
            ]
          ]
        },
        {
          "id": 40,
          "component": 39,
          "parent": 1,
          "transform": [
            [
              1.0,
              0.0,
              0.0,
              0.0
            ],
            [
              0.0,
              1.0,
              0.0,
              0.0
            ],
            [
              0.0,
              0.0,
              1.0,
              0.0
            ]
          ]
        },
        {
          "id": 43,
          "component": 42,
          "parent": 1,
          "transform": [
            [
              1.0,
              0.0,
              0.0,
              0.0
            ],
            [
              0.0,
              1.0,
              0.0,
              0.0
            ],
            [
              0.0,
              0.0,
              1.0,
              0.0
            ]
          ]
        }
      ],
      "parameters": [
        {
          "name": "side_wall_mm",
          "expression": "5 mm",
          "unit": "mm"
        },
        {
          "name": "fillet_radius_mm",
          "expression": "0.2 mm",
          "unit": "mm"
        },
        {
          "name": "dovetail_side_clearance_mm",
          "expression": "0.24 mm",
          "unit": "mm"
        }
      ],
      "features": [
        {
          "id": 5,
          "component": 3,
          "type": "sketch"
        },
        {
          "id": 6,
          "component": 3,
          "type": "extrude"
        },
        {
          "id": 7,
          "component": 3,
          "type": "sketch"
        },
        {
          "id": 8,
          "component": 3,
          "type": "extrude"
        },
        {
          "id": 9,
          "component": 3,
          "type": "sketch"
        },
        {
          "id": 10,
          "component": 3,
          "type": "extrude"
        },
        {
          "id": 11,
          "component": 3,
          "type": "sketch"
        },
        {
          "id": 12,
          "component": 3,
          "type": "extrude"
        },
        {
          "id": 13,
          "component": 3,
          "type": "sketch"
        },
        {
          "id": 14,
          "component": 3,
          "type": "extrude"
        },
        {
          "id": 15,
          "component": 3,
          "type": "combine"
        },
        {
          "id": 16,
          "component": 3,
          "type": "fillet"
        },
        {
          "id": 20,
          "component": 18,
          "type": "sketch"
        },
        {
          "id": 21,
          "component": 18,
          "type": "extrude"
        },
        {
          "id": 22,
          "component": 18,
          "type": "fillet"
        },
        {
          "id": 25,
          "component": 23,
          "type": "sketch"
        },
        {
          "id": 26,
          "component": 23,
          "type": "extrude"
        },
        {
          "id": 27,
          "component": 23,
          "type": "sketch"
        },
        {
          "id": 28,
          "component": 23,
          "type": "extrude"
        },
        {
          "id": 29,
          "component": 23,
          "type": "sketch"
        },
        {
          "id": 30,
          "component": 23,
          "type": "extrude"
        },
        {
          "id": 31,
          "component": 23,
          "type": "sketch"
        },
        {
          "id": 32,
          "component": 23,
          "type": "extrude"
        },
        {
          "id": 33,
          "component": 23,
          "type": "combine"
        },
        {
          "id": 34,
          "component": 23,
          "type": "sketch"
        },
        {
          "id": 35,
          "component": 23,
          "type": "extrude"
        },
        {
          "id": 36,
          "component": 23,
          "type": "combine"
        },
        {
          "id": 37,
          "component": 23,
          "type": "fillet"
        },
        {
          "id": 41,
          "component": 39,
          "type": "box"
        },
        {
          "id": 44,
          "component": 42,
          "type": "sketch"
        },
        {
          "id": 45,
          "component": 42,
          "type": "extrude"
        }
      ]
    }
  },
  {
    "state": "edited-reopened",
    "file": "edited-reopened.sc",
    "bytes": 619859,
    "measured": {
      "solids": 7,
      "parts": [
        {
          "volume": 3787.826761276137,
          "bounds": [
            [
              24.0,
              -28.000000000000004,
              -3.2
            ],
            [
              36.2,
              28.0,
              13.500000000000004
            ]
          ]
        },
        {
          "volume": 3787.826761276137,
          "bounds": [
            [
              -36.2,
              -28.0,
              -3.2
            ],
            [
              -24.0,
              28.000000000000004,
              13.500000000000004
            ]
          ]
        },
        {
          "volume": 2231.2980102423617,
          "bounds": [
            [
              -28.8,
              -14.43119386982179,
              9.999999999999998
            ],
            [
              28.8,
              14.43119386982179,
              13.0
            ]
          ]
        },
        {
          "volume": 2835.2556367064294,
          "bounds": [
            [
              28.0,
              -27.0,
              4.999999999999997
            ],
            [
              36.20000000000001,
              27.0,
              18.200000000000003
            ]
          ]
        },
        {
          "volume": 2835.2556367064294,
          "bounds": [
            [
              -36.20000000000001,
              -27.0,
              4.999999999999997
            ],
            [
              -28.0,
              27.0,
              18.200000000000003
            ]
          ]
        },
        {
          "volume": 60000.0,
          "bounds": [
            [
              -30.0,
              -50.0,
              0.0
            ],
            [
              30.0,
              50.0,
              10.0
            ]
          ]
        },
        {
          "volume": 6370.832763209783,
          "bounds": [
            [
              -30.000000000000004,
              -26.885465505693233,
              13.0
            ],
            [
              30.0,
              26.885465505693244,
              16.0
            ]
          ]
        }
      ],
      "volume": 81848.29556941727,
      "bounds": [
        [
          -36.20000000000001,
          -50.0,
          -3.2
        ],
        [
          36.20000000000001,
          50.0,
          18.200000000000003
        ]
      ]
    },
    "step_volume": 81848.29552523135,
    "step_fixed_volume": 81848.29543077225,
    "step_integration_error": 8.941444493753829e-10,
    "step_solids": 7,
    "points": [
      {
        "point": [
          0,
          0,
          5
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0,
          0,
          14.5
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0,
          0,
          11.5
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          29,
          0,
          17
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -29,
          0,
          17
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0,
          0,
          17
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          0,
          51,
          5
        ],
        "expected": false,
        "actual": false
      }
    ],
    "step_parts": [
      {
        "volume": 3787.826734782791,
        "bounds": [
          [
            23.99999989999998,
            -28.000000100000012,
            -3.200000100000002
          ],
          [
            36.20000010000002,
            28.000000100000015,
            13.500000100000005
          ]
        ]
      },
      {
        "volume": 3787.826734782791,
        "bounds": [
          [
            -36.20000010000002,
            -28.000000100000015,
            -3.200000100000002
          ],
          [
            -23.99999989999998,
            28.000000100000012,
            13.500000100000005
          ]
        ]
      },
      {
        "volume": 2231.2980102423685,
        "bounds": [
          [
            -28.80000010000001,
            -14.431193969821793,
            9.999999899999995
          ],
          [
            28.80000010000001,
            14.431193969821793,
            13.000000100000003
          ]
        ]
      },
      {
        "volume": 2835.2556411068135,
        "bounds": [
          [
            27.999999899999988,
            -27.00000010000001,
            4.999999899999998
          ],
          [
            36.200000100000025,
            27.00000010000001,
            18.20000010000001
          ]
        ]
      },
      {
        "volume": 2835.2556411068135,
        "bounds": [
          [
            -36.200000100000025,
            -27.00000010000001,
            4.999999899999998
          ],
          [
            -27.999999899999988,
            27.00000010000001,
            18.20000010000001
          ]
        ]
      },
      {
        "volume": 60000.0,
        "bounds": [
          [
            -30.0,
            -50.0,
            0.0
          ],
          [
            30.0,
            50.0,
            10.0
          ]
        ]
      },
      {
        "volume": 6370.832763209781,
        "bounds": [
          [
            -30.000000000000004,
            -26.885465505693233,
            13.0
          ],
          [
            30.0,
            26.885465505693244,
            16.0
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
    ],
    "errors": [],
    "native_structure": {
      "format": "solidcraft/107",
      "root_id": 0,
      "components": [
        {
          "id": 1,
          "name": "Vertical Side Dovetail Clamp"
        },
        {
          "id": 3,
          "name": "Rail"
        },
        {
          "id": 18,
          "name": "Center Bridge"
        },
        {
          "id": 23,
          "name": "Jaw"
        },
        {
          "id": 39,
          "name": "Wooden Slat"
        },
        {
          "id": 42,
          "name": "Acrylic Character"
        }
      ],
      "occurrences": [
        {
          "id": 2,
          "component": 1,
          "parent": 0,
          "transform": [
            [
              1.0,
              0.0,
              0.0,
              0.0
            ],
            [
              0.0,
              1.0,
              0.0,
              0.0
            ],
            [
              0.0,
              0.0,
              1.0,
              0.0
            ]
          ]
        },
        {
          "id": 4,
          "component": 3,
          "parent": 1,
          "transform": [
            [
              1.0,
              0.0,
              0.0,
              0.0
            ],
            [
              0.0,
              1.0,
              0.0,
              0.0
            ],
            [
              0.0,
              0.0,
              1.0,
              0.0
            ]
          ]
        },
        {
          "id": 17,
          "component": 3,
          "parent": 1,
          "transform": [
            [
              -1.0,
              0.0,
              0.0,
              0.0
            ],
            [
              0.0,
              -1.0,
              0.0,
              0.0
            ],
            [
              0.0,
              0.0,
              1.0,
              0.0
            ]
          ]
        },
        {
          "id": 19,
          "component": 18,
          "parent": 1,
          "transform": [
            [
              1.0,
              0.0,
              0.0,
              0.0
            ],
            [
              0.0,
              1.0,
              0.0,
              0.0
            ],
            [
              0.0,
              0.0,
              1.0,
              0.0
            ]
          ]
        },
        {
          "id": 24,
          "component": 23,
          "parent": 1,
          "transform": [
            [
              1.0,
              0.0,
              0.0,
              0.0
            ],
            [
              0.0,
              1.0,
              0.0,
              0.0
            ],
            [
              0.0,
              0.0,
              1.0,
              0.0
            ]
          ]
        },
        {
          "id": 38,
          "component": 23,
          "parent": 1,
          "transform": [
            [
              -1.0,
              0.0,
              0.0,
              0.0
            ],
            [
              0.0,
              -1.0,
              0.0,
              0.0
            ],
            [
              0.0,
              0.0,
              1.0,
              0.0
            ]
          ]
        },
        {
          "id": 40,
          "component": 39,
          "parent": 1,
          "transform": [
            [
              1.0,
              0.0,
              0.0,
              0.0
            ],
            [
              0.0,
              1.0,
              0.0,
              0.0
            ],
            [
              0.0,
              0.0,
              1.0,
              0.0
            ]
          ]
        },
        {
          "id": 43,
          "component": 42,
          "parent": 1,
          "transform": [
            [
              1.0,
              0.0,
              0.0,
              0.0
            ],
            [
              0.0,
              1.0,
              0.0,
              0.0
            ],
            [
              0.0,
              0.0,
              1.0,
              0.0
            ]
          ]
        }
      ],
      "parameters": [
        {
          "name": "side_wall_mm",
          "expression": "6 mm",
          "unit": "mm"
        },
        {
          "name": "fillet_radius_mm",
          "expression": "0.2 mm",
          "unit": "mm"
        },
        {
          "name": "dovetail_side_clearance_mm",
          "expression": "0.24 mm",
          "unit": "mm"
        }
      ],
      "features": [
        {
          "id": 5,
          "component": 3,
          "type": "sketch"
        },
        {
          "id": 6,
          "component": 3,
          "type": "extrude"
        },
        {
          "id": 7,
          "component": 3,
          "type": "sketch"
        },
        {
          "id": 8,
          "component": 3,
          "type": "extrude"
        },
        {
          "id": 9,
          "component": 3,
          "type": "sketch"
        },
        {
          "id": 10,
          "component": 3,
          "type": "extrude"
        },
        {
          "id": 11,
          "component": 3,
          "type": "sketch"
        },
        {
          "id": 12,
          "component": 3,
          "type": "extrude"
        },
        {
          "id": 13,
          "component": 3,
          "type": "sketch"
        },
        {
          "id": 14,
          "component": 3,
          "type": "extrude"
        },
        {
          "id": 15,
          "component": 3,
          "type": "combine"
        },
        {
          "id": 16,
          "component": 3,
          "type": "fillet"
        },
        {
          "id": 20,
          "component": 18,
          "type": "sketch"
        },
        {
          "id": 21,
          "component": 18,
          "type": "extrude"
        },
        {
          "id": 22,
          "component": 18,
          "type": "fillet"
        },
        {
          "id": 25,
          "component": 23,
          "type": "sketch"
        },
        {
          "id": 26,
          "component": 23,
          "type": "extrude"
        },
        {
          "id": 27,
          "component": 23,
          "type": "sketch"
        },
        {
          "id": 28,
          "component": 23,
          "type": "extrude"
        },
        {
          "id": 29,
          "component": 23,
          "type": "sketch"
        },
        {
          "id": 30,
          "component": 23,
          "type": "extrude"
        },
        {
          "id": 31,
          "component": 23,
          "type": "sketch"
        },
        {
          "id": 32,
          "component": 23,
          "type": "extrude"
        },
        {
          "id": 33,
          "component": 23,
          "type": "combine"
        },
        {
          "id": 34,
          "component": 23,
          "type": "sketch"
        },
        {
          "id": 35,
          "component": 23,
          "type": "extrude"
        },
        {
          "id": 36,
          "component": 23,
          "type": "combine"
        },
        {
          "id": 37,
          "component": 23,
          "type": "fillet"
        },
        {
          "id": 41,
          "component": 39,
          "type": "box"
        },
        {
          "id": 44,
          "component": 42,
          "type": "sketch"
        },
        {
          "id": 45,
          "component": 42,
          "type": "extrude"
        }
      ]
    }
  }
]
```

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 79925.44122922997,
    "bounds": [
      [
        -35.2,
        -50,
        -3.2
      ],
      [
        35.2,
        50,
        18.2
      ]
    ],
    "solids": 7,
    "error": null,
    "parts": [
      {
        "name": "Right Rail",
        "volume": 3268.7691881040464,
        "bounds": [
          [
            24,
            -28,
            -3.2
          ],
          [
            35.2,
            28,
            13.5
          ]
        ]
      },
      {
        "name": "Left Rail",
        "volume": 3268.7691881040464,
        "bounds": [
          [
            -35.2,
            -28,
            -3.2
          ],
          [
            -24,
            28,
            13.5
          ]
        ]
      },
      {
        "name": "Center Bridge",
        "volume": 2231.2980102630822,
        "bounds": [
          [
            -28.8,
            -14.431193869821788,
            10
          ],
          [
            28.8,
            14.431193869821788,
            13
          ]
        ]
      },
      {
        "name": "Right Jaw",
        "volume": 2392.8860397745066,
        "bounds": [
          [
            28,
            -27,
            5
          ],
          [
            35.2,
            27,
            18.2
          ]
        ]
      },
      {
        "name": "Left Jaw",
        "volume": 2392.8860397745066,
        "bounds": [
          [
            -35.2,
            -27,
            5
          ],
          [
            -28,
            27,
            18.2
          ]
        ]
      },
      {
        "name": "Wooden Slat",
        "volume": 60000,
        "bounds": [
          [
            -30,
            -50,
            0
          ],
          [
            30,
            50,
            10
          ]
        ]
      },
      {
        "name": "Acrylic Character",
        "volume": 6370.832763209781,
        "bounds": [
          [
            -30,
            -26.885465505693237,
            13
          ],
          [
            30,
            26.885465505693237,
            16
          ]
        ]
      }
    ]
  },
  "measured": {
    "solids": 7,
    "parts": [
      {
        "volume": 3268.769098655144,
        "bounds": [
          [
            24.0,
            -28.0,
            -3.2
          ],
          [
            35.2,
            28.0,
            13.5
          ]
        ]
      },
      {
        "volume": 3268.769098655144,
        "bounds": [
          [
            -35.2,
            -28.0,
            -3.2
          ],
          [
            -24.0,
            28.0,
            13.5
          ]
        ]
      },
      {
        "volume": 2231.2980102423667,
        "bounds": [
          [
            -28.8,
            -14.431193869821788,
            10.0
          ],
          [
            28.8,
            14.431193869821788,
            13.0000001
          ]
        ]
      },
      {
        "volume": 2392.8859730453223,
        "bounds": [
          [
            28.0,
            -27.0,
            4.999999999999999
          ],
          [
            35.2,
            27.0,
            18.2
          ]
        ]
      },
      {
        "volume": 2392.8859730453223,
        "bounds": [
          [
            -35.2,
            -27.0,
            4.999999999999999
          ],
          [
            -28.0,
            27.0,
            18.2
          ]
        ]
      },
      {
        "volume": 60000.0,
        "bounds": [
          [
            -30.0,
            -50.0,
            0.0
          ],
          [
            30.0,
            50.0,
            10.0
          ]
        ]
      },
      {
        "volume": 6370.832763209784,
        "bounds": [
          [
            -30.0,
            -26.885465505693237,
            13.0
          ],
          [
            30.0,
            26.885465505693244,
            16.0
          ]
        ]
      }
    ],
    "volume": 79925.44091685308,
    "bounds": [
      [
        -35.2,
        -50.0,
        -3.2
      ],
      [
        35.2,
        50.0,
        18.2
      ]
    ]
  },
  "step_volume": 79925.44091685423,
  "step_fixed_volume": 79925.44091685418,
  "step_integration_error": 4.678940627065659e-15,
  "problem": null,
  "assertions": []
}
```

### Individual assembly solids and interference

```json
{
  "expected": [
    {
      "name": "Right Rail",
      "volume": 3268.7691881040464,
      "bounds": [
        [
          24,
          -28,
          -3.2
        ],
        [
          35.2,
          28,
          13.5
        ]
      ]
    },
    {
      "name": "Left Rail",
      "volume": 3268.7691881040464,
      "bounds": [
        [
          -35.2,
          -28,
          -3.2
        ],
        [
          -24,
          28,
          13.5
        ]
      ]
    },
    {
      "name": "Center Bridge",
      "volume": 2231.2980102630822,
      "bounds": [
        [
          -28.8,
          -14.431193869821788,
          10
        ],
        [
          28.8,
          14.431193869821788,
          13
        ]
      ]
    },
    {
      "name": "Right Jaw",
      "volume": 2392.8860397745066,
      "bounds": [
        [
          28,
          -27,
          5
        ],
        [
          35.2,
          27,
          18.2
        ]
      ]
    },
    {
      "name": "Left Jaw",
      "volume": 2392.8860397745066,
      "bounds": [
        [
          -35.2,
          -27,
          5
        ],
        [
          -28,
          27,
          18.2
        ]
      ]
    },
    {
      "name": "Wooden Slat",
      "volume": 60000,
      "bounds": [
        [
          -30,
          -50,
          0
        ],
        [
          30,
          50,
          10
        ]
      ]
    },
    {
      "name": "Acrylic Character",
      "volume": 6370.832763209781,
      "bounds": [
        [
          -30,
          -26.885465505693237,
          13
        ],
        [
          30,
          26.885465505693237,
          16
        ]
      ]
    }
  ],
  "native": [
    {
      "volume": 3268.769098655144,
      "bounds": [
        [
          24.0,
          -28.0,
          -3.2
        ],
        [
          35.2,
          28.0,
          13.5
        ]
      ]
    },
    {
      "volume": 3268.769098655144,
      "bounds": [
        [
          -35.2,
          -28.0,
          -3.2
        ],
        [
          -24.0,
          28.0,
          13.5
        ]
      ]
    },
    {
      "volume": 2231.2980102423667,
      "bounds": [
        [
          -28.8,
          -14.431193869821788,
          10.0
        ],
        [
          28.8,
          14.431193869821788,
          13.0000001
        ]
      ]
    },
    {
      "volume": 2392.8859730453223,
      "bounds": [
        [
          28.0,
          -27.0,
          4.999999999999999
        ],
        [
          35.2,
          27.0,
          18.2
        ]
      ]
    },
    {
      "volume": 2392.8859730453223,
      "bounds": [
        [
          -35.2,
          -27.0,
          4.999999999999999
        ],
        [
          -28.0,
          27.0,
          18.2
        ]
      ]
    },
    {
      "volume": 60000.0,
      "bounds": [
        [
          -30.0,
          -50.0,
          0.0
        ],
        [
          30.0,
          50.0,
          10.0
        ]
      ]
    },
    {
      "volume": 6370.832763209784,
      "bounds": [
        [
          -30.0,
          -26.885465505693237,
          13.0
        ],
        [
          30.0,
          26.885465505693244,
          16.0
        ]
      ]
    }
  ],
  "step": [
    {
      "volume": 3268.769098655224,
      "bounds": [
        [
          24.0,
          -28.0,
          -3.2
        ],
        [
          35.2,
          28.0,
          13.5
        ]
      ]
    },
    {
      "volume": 3268.769098655224,
      "bounds": [
        [
          -35.2,
          -28.0,
          -3.2
        ],
        [
          -24.0,
          28.0,
          13.5
        ]
      ]
    },
    {
      "volume": 2231.2980102431484,
      "bounds": [
        [
          -28.8,
          -14.43119386982,
          9.9999999
        ],
        [
          28.8,
          14.431193869822,
          13.0000001
        ]
      ]
    },
    {
      "volume": 2392.8859730453737,
      "bounds": [
        [
          28.0,
          -27.0,
          5.0
        ],
        [
          35.2,
          27.0,
          18.2
        ]
      ]
    },
    {
      "volume": 2392.8859730453737,
      "bounds": [
        [
          -35.2,
          -27.0,
          5.0
        ],
        [
          -28.0,
          27.0,
          18.2
        ]
      ]
    },
    {
      "volume": 60000.0,
      "bounds": [
        [
          -30.0,
          -50.0,
          0.0
        ],
        [
          30.0,
          50.0,
          10.0
        ]
      ]
    },
    {
      "volume": 6370.832763209896,
      "bounds": [
        [
          -30.0,
          -26.88546550569,
          13.0
        ],
        [
          30.0,
          26.885465505693,
          16.0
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
| As built | 79925.44091685308 / 79925.441 | PASS |
| side_wall_mm = 6 mm · [picture](mitcad/edit-01.png) | 81848.29557166426 / 81848.296 | PASS |

All local probe coordinates and expected values are in result.json.

### Native save and reopen

```json
[
  {
    "state": "nominal-reopened",
    "file": "nominal-reopened.mitcad",
    "bytes": 138098,
    "measured": {
      "solids": 7,
      "parts": [
        {
          "volume": 3268.769098655144,
          "bounds": [
            [
              24.0,
              -28.0,
              -3.2
            ],
            [
              35.2,
              28.0,
              13.5
            ]
          ]
        },
        {
          "volume": 3268.769098655144,
          "bounds": [
            [
              -35.2,
              -28.0,
              -3.2
            ],
            [
              -24.0,
              28.0,
              13.5
            ]
          ]
        },
        {
          "volume": 2231.2980102423667,
          "bounds": [
            [
              -28.8,
              -14.431193869821788,
              10.0
            ],
            [
              28.8,
              14.431193869821788,
              13.0000001
            ]
          ]
        },
        {
          "volume": 2392.8859730453223,
          "bounds": [
            [
              28.0,
              -27.0,
              4.999999999999999
            ],
            [
              35.2,
              27.0,
              18.2
            ]
          ]
        },
        {
          "volume": 2392.8859730453223,
          "bounds": [
            [
              -35.2,
              -27.0,
              4.999999999999999
            ],
            [
              -28.0,
              27.0,
              18.2
            ]
          ]
        },
        {
          "volume": 60000.0,
          "bounds": [
            [
              -30.0,
              -50.0,
              0.0
            ],
            [
              30.0,
              50.0,
              10.0
            ]
          ]
        },
        {
          "volume": 6370.832763209784,
          "bounds": [
            [
              -30.0,
              -26.885465505693237,
              13.0
            ],
            [
              30.0,
              26.885465505693244,
              16.0
            ]
          ]
        }
      ],
      "volume": 79925.44091685308,
      "bounds": [
        [
          -35.2,
          -50.0,
          -3.2
        ],
        [
          35.2,
          50.0,
          18.2
        ]
      ]
    },
    "step_volume": 79925.44091685423,
    "step_fixed_volume": 79925.44091685418,
    "step_integration_error": 4.678940627065659e-15,
    "step_solids": 7,
    "points": [
      {
        "point": [
          0,
          0,
          5
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0,
          0,
          14.5
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0,
          0,
          11.5
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          29,
          0,
          17
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -29,
          0,
          17
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0,
          0,
          17
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          0,
          51,
          5
        ],
        "expected": false,
        "actual": false
      }
    ],
    "step_parts": [
      {
        "volume": 3268.769098655224,
        "bounds": [
          [
            24.0,
            -28.0,
            -3.2
          ],
          [
            35.2,
            28.0,
            13.5
          ]
        ]
      },
      {
        "volume": 3268.769098655224,
        "bounds": [
          [
            -35.2,
            -28.0,
            -3.2
          ],
          [
            -24.0,
            28.0,
            13.5
          ]
        ]
      },
      {
        "volume": 2231.2980102431484,
        "bounds": [
          [
            -28.8,
            -14.43119386982,
            9.9999999
          ],
          [
            28.8,
            14.431193869822,
            13.0000001
          ]
        ]
      },
      {
        "volume": 2392.8859730453737,
        "bounds": [
          [
            28.0,
            -27.0,
            5.0
          ],
          [
            35.2,
            27.0,
            18.2
          ]
        ]
      },
      {
        "volume": 2392.8859730453737,
        "bounds": [
          [
            -35.2,
            -27.0,
            5.0
          ],
          [
            -28.0,
            27.0,
            18.2
          ]
        ]
      },
      {
        "volume": 60000.0,
        "bounds": [
          [
            -30.0,
            -50.0,
            0.0
          ],
          [
            30.0,
            50.0,
            10.0
          ]
        ]
      },
      {
        "volume": 6370.832763209896,
        "bounds": [
          [
            -30.0,
            -26.88546550569,
            13.0
          ],
          [
            30.0,
            26.885465505693,
            16.0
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
    ],
    "errors": [],
    "native_structure": {
      "format": "mitcad",
      "root_id": "C0",
      "components": [
        {
          "id": "C2",
          "name": "Vertical Side Dovetail Clamp"
        },
        {
          "id": "C3",
          "name": "Rail"
        },
        {
          "id": "C4",
          "name": "Center Bridge"
        },
        {
          "id": "C5",
          "name": "Jaw"
        },
        {
          "id": "C6",
          "name": "Wooden Slat"
        },
        {
          "id": "C7",
          "name": "Acrylic Character"
        }
      ],
      "occurrences": [
        {
          "id": "O2",
          "component": "C2",
          "parent": "C0",
          "transform": [
            [
              1,
              0,
              0,
              0
            ],
            [
              0,
              1,
              0,
              0
            ],
            [
              0,
              0,
              1,
              0
            ]
          ]
        },
        {
          "id": "O3",
          "component": "C3",
          "parent": "C2",
          "transform": [
            [
              1,
              0,
              0,
              0
            ],
            [
              0,
              1,
              0,
              0
            ],
            [
              0,
              0,
              1,
              0
            ]
          ]
        },
        {
          "id": "O4",
          "component": "C3",
          "parent": "C2",
          "transform": [
            [
              -1.0,
              0.0,
              0.0,
              0.0
            ],
            [
              0.0,
              -1.0,
              0.0,
              0.0
            ],
            [
              0.0,
              0.0,
              1.0,
              0.0
            ]
          ]
        },
        {
          "id": "O5",
          "component": "C4",
          "parent": "C2",
          "transform": [
            [
              1,
              0,
              0,
              0
            ],
            [
              0,
              1,
              0,
              0
            ],
            [
              0,
              0,
              1,
              0
            ]
          ]
        },
        {
          "id": "O6",
          "component": "C5",
          "parent": "C2",
          "transform": [
            [
              1,
              0,
              0,
              0
            ],
            [
              0,
              1,
              0,
              0
            ],
            [
              0,
              0,
              1,
              0
            ]
          ]
        },
        {
          "id": "O7",
          "component": "C5",
          "parent": "C2",
          "transform": [
            [
              -1.0,
              0.0,
              0.0,
              0.0
            ],
            [
              0.0,
              -1.0,
              0.0,
              0.0
            ],
            [
              0.0,
              0.0,
              1.0,
              0.0
            ]
          ]
        },
        {
          "id": "O8",
          "component": "C6",
          "parent": "C2",
          "transform": [
            [
              1,
              0,
              0,
              0
            ],
            [
              0,
              1,
              0,
              0
            ],
            [
              0,
              0,
              1,
              0
            ]
          ]
        },
        {
          "id": "O9",
          "component": "C7",
          "parent": "C2",
          "transform": [
            [
              1,
              0,
              0,
              0
            ],
            [
              0,
              1,
              0,
              0
            ],
            [
              0,
              0,
              1,
              0
            ]
          ]
        }
      ],
      "parameters": [
        {
          "name": "side_wall_mm",
          "expression": "5 mm",
          "unit": "mm"
        },
        {
          "name": "fillet_radius_mm",
          "expression": "0.2 mm",
          "unit": "mm"
        },
        {
          "name": "dovetail_side_clearance_mm",
          "expression": "0.24 mm",
          "unit": "mm"
        }
      ],
      "features": [
        {
          "id": "F1",
          "component": "C3",
          "type": "sketch"
        },
        {
          "id": "F2",
          "component": "C3",
          "type": "extrude"
        },
        {
          "id": "F3",
          "component": "C3",
          "type": "sketch"
        },
        {
          "id": "F4",
          "component": "C3",
          "type": "extrude"
        },
        {
          "id": "F100004",
          "component": "C3",
          "type": "combine"
        },
        {
          "id": "F5",
          "component": "C3",
          "type": "sketch"
        },
        {
          "id": "F6",
          "component": "C3",
          "type": "extrude"
        },
        {
          "id": "F100006",
          "component": "C3",
          "type": "combine"
        },
        {
          "id": "F7",
          "component": "C3",
          "type": "construction_plane"
        },
        {
          "id": "F8",
          "component": "C3",
          "type": "sketch"
        },
        {
          "id": "F9",
          "component": "C3",
          "type": "extrude"
        },
        {
          "id": "F100009",
          "component": "C3",
          "type": "combine"
        },
        {
          "id": "F10",
          "component": "C3",
          "type": "sketch"
        },
        {
          "id": "F11",
          "component": "C3",
          "type": "extrude"
        },
        {
          "id": "F100011",
          "component": "C3",
          "type": "combine"
        },
        {
          "id": "F12",
          "component": "C3",
          "type": "combine"
        },
        {
          "id": "F13",
          "component": "C3",
          "type": "fillet"
        },
        {
          "id": "F14",
          "component": "C4",
          "type": "sketch"
        },
        {
          "id": "F15",
          "component": "C4",
          "type": "extrude"
        },
        {
          "id": "F16",
          "component": "C4",
          "type": "fillet"
        },
        {
          "id": "F17",
          "component": "C5",
          "type": "sketch"
        },
        {
          "id": "F18",
          "component": "C5",
          "type": "extrude"
        },
        {
          "id": "F19",
          "component": "C5",
          "type": "sketch"
        },
        {
          "id": "F20",
          "component": "C5",
          "type": "extrude"
        },
        {
          "id": "F21",
          "component": "C5",
          "type": "sketch"
        },
        {
          "id": "F22",
          "component": "C5",
          "type": "extrude"
        },
        {
          "id": "F23",
          "component": "C5",
          "type": "sketch"
        },
        {
          "id": "F24",
          "component": "C5",
          "type": "extrude"
        },
        {
          "id": "F25",
          "component": "C5",
          "type": "combine"
        },
        {
          "id": "F26",
          "component": "C5",
          "type": "sketch"
        },
        {
          "id": "F27",
          "component": "C5",
          "type": "extrude"
        },
        {
          "id": "F28",
          "component": "C5",
          "type": "combine"
        },
        {
          "id": "F29",
          "component": "C5",
          "type": "fillet"
        },
        {
          "id": "F30",
          "component": "C6",
          "type": "box"
        },
        {
          "id": "F31",
          "component": "C7",
          "type": "sketch"
        },
        {
          "id": "F32",
          "component": "C7",
          "type": "extrude"
        }
      ]
    }
  },
  {
    "state": "edited-reopened",
    "file": "edited-reopened.mitcad",
    "bytes": 138098,
    "measured": {
      "solids": 7,
      "parts": [
        {
          "volume": 3787.8267623447778,
          "bounds": [
            [
              24.0,
              -28.0,
              -3.2
            ],
            [
              36.2,
              28.0,
              13.5
            ]
          ]
        },
        {
          "volume": 3787.8267623447778,
          "bounds": [
            [
              -36.2,
              -28.0,
              -3.2
            ],
            [
              -24.0,
              28.0,
              13.5
            ]
          ]
        },
        {
          "volume": 2231.2980102423667,
          "bounds": [
            [
              -28.8,
              -14.431193869821788,
              10.0
            ],
            [
              28.8,
              14.431193869821788,
              13.0000001
            ]
          ]
        },
        {
          "volume": 2835.2556367612783,
          "bounds": [
            [
              28.0,
              -27.0,
              4.999999999999999
            ],
            [
              36.2,
              27.0,
              18.2
            ]
          ]
        },
        {
          "volume": 2835.2556367612783,
          "bounds": [
            [
              -36.2,
              -27.0,
              4.999999999999999
            ],
            [
              -28.0,
              27.0,
              18.2
            ]
          ]
        },
        {
          "volume": 60000.0,
          "bounds": [
            [
              -30.0,
              -50.0,
              0.0
            ],
            [
              30.0,
              50.0,
              10.0
            ]
          ]
        },
        {
          "volume": 6370.832763209784,
          "bounds": [
            [
              -30.0,
              -26.885465505693237,
              13.0
            ],
            [
              30.0,
              26.885465505693244,
              16.0
            ]
          ]
        }
      ],
      "volume": 81848.29557166426,
      "bounds": [
        [
          -36.2,
          -50.0,
          -3.2
        ],
        [
          36.2,
          50.0,
          18.2
        ]
      ]
    },
    "step_volume": 81848.29557166544,
    "step_fixed_volume": 81848.29557166537,
    "step_integration_error": 6.681307860543044e-15,
    "step_solids": 7,
    "points": [
      {
        "point": [
          0,
          0,
          5
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0,
          0,
          14.5
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0,
          0,
          11.5
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          29,
          0,
          17
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -29,
          0,
          17
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0,
          0,
          17
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          0,
          51,
          5
        ],
        "expected": false,
        "actual": false
      }
    ],
    "step_parts": [
      {
        "volume": 3787.826762344856,
        "bounds": [
          [
            24.0,
            -28.0,
            -3.2
          ],
          [
            36.2,
            28.0,
            13.5
          ]
        ]
      },
      {
        "volume": 3787.826762344856,
        "bounds": [
          [
            -36.2,
            -28.0,
            -3.2
          ],
          [
            -24.0,
            28.0,
            13.5
          ]
        ]
      },
      {
        "volume": 2231.2980102431484,
        "bounds": [
          [
            -28.8,
            -14.43119386982,
            9.9999999
          ],
          [
            28.8,
            14.431193869822,
            13.0000001
          ]
        ]
      },
      {
        "volume": 2835.2556367613374,
        "bounds": [
          [
            28.0,
            -27.0,
            5.0
          ],
          [
            36.2,
            27.0,
            18.2
          ]
        ]
      },
      {
        "volume": 2835.2556367613374,
        "bounds": [
          [
            -36.2,
            -27.0,
            5.0
          ],
          [
            -28.0,
            27.0,
            18.2
          ]
        ]
      },
      {
        "volume": 60000.0,
        "bounds": [
          [
            -30.0,
            -50.0,
            0.0
          ],
          [
            30.0,
            50.0,
            10.0
          ]
        ]
      },
      {
        "volume": 6370.832763209896,
        "bounds": [
          [
            -30.0,
            -26.88546550569,
            13.0
          ],
          [
            30.0,
            26.885465505693,
            16.0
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
    ],
    "errors": [],
    "native_structure": {
      "format": "mitcad",
      "root_id": "C0",
      "components": [
        {
          "id": "C2",
          "name": "Vertical Side Dovetail Clamp"
        },
        {
          "id": "C3",
          "name": "Rail"
        },
        {
          "id": "C4",
          "name": "Center Bridge"
        },
        {
          "id": "C5",
          "name": "Jaw"
        },
        {
          "id": "C6",
          "name": "Wooden Slat"
        },
        {
          "id": "C7",
          "name": "Acrylic Character"
        }
      ],
      "occurrences": [
        {
          "id": "O2",
          "component": "C2",
          "parent": "C0",
          "transform": [
            [
              1,
              0,
              0,
              0
            ],
            [
              0,
              1,
              0,
              0
            ],
            [
              0,
              0,
              1,
              0
            ]
          ]
        },
        {
          "id": "O3",
          "component": "C3",
          "parent": "C2",
          "transform": [
            [
              1,
              0,
              0,
              0
            ],
            [
              0,
              1,
              0,
              0
            ],
            [
              0,
              0,
              1,
              0
            ]
          ]
        },
        {
          "id": "O4",
          "component": "C3",
          "parent": "C2",
          "transform": [
            [
              -1.0,
              0.0,
              0.0,
              0.0
            ],
            [
              0.0,
              -1.0,
              0.0,
              0.0
            ],
            [
              0.0,
              0.0,
              1.0,
              0.0
            ]
          ]
        },
        {
          "id": "O5",
          "component": "C4",
          "parent": "C2",
          "transform": [
            [
              1,
              0,
              0,
              0
            ],
            [
              0,
              1,
              0,
              0
            ],
            [
              0,
              0,
              1,
              0
            ]
          ]
        },
        {
          "id": "O6",
          "component": "C5",
          "parent": "C2",
          "transform": [
            [
              1,
              0,
              0,
              0
            ],
            [
              0,
              1,
              0,
              0
            ],
            [
              0,
              0,
              1,
              0
            ]
          ]
        },
        {
          "id": "O7",
          "component": "C5",
          "parent": "C2",
          "transform": [
            [
              -1.0,
              0.0,
              0.0,
              0.0
            ],
            [
              0.0,
              -1.0,
              0.0,
              0.0
            ],
            [
              0.0,
              0.0,
              1.0,
              0.0
            ]
          ]
        },
        {
          "id": "O8",
          "component": "C6",
          "parent": "C2",
          "transform": [
            [
              1,
              0,
              0,
              0
            ],
            [
              0,
              1,
              0,
              0
            ],
            [
              0,
              0,
              1,
              0
            ]
          ]
        },
        {
          "id": "O9",
          "component": "C7",
          "parent": "C2",
          "transform": [
            [
              1,
              0,
              0,
              0
            ],
            [
              0,
              1,
              0,
              0
            ],
            [
              0,
              0,
              1,
              0
            ]
          ]
        }
      ],
      "parameters": [
        {
          "name": "side_wall_mm",
          "expression": "6 mm",
          "unit": "mm"
        },
        {
          "name": "fillet_radius_mm",
          "expression": "0.2 mm",
          "unit": "mm"
        },
        {
          "name": "dovetail_side_clearance_mm",
          "expression": "0.24 mm",
          "unit": "mm"
        }
      ],
      "features": [
        {
          "id": "F1",
          "component": "C3",
          "type": "sketch"
        },
        {
          "id": "F2",
          "component": "C3",
          "type": "extrude"
        },
        {
          "id": "F3",
          "component": "C3",
          "type": "sketch"
        },
        {
          "id": "F4",
          "component": "C3",
          "type": "extrude"
        },
        {
          "id": "F100004",
          "component": "C3",
          "type": "combine"
        },
        {
          "id": "F5",
          "component": "C3",
          "type": "sketch"
        },
        {
          "id": "F6",
          "component": "C3",
          "type": "extrude"
        },
        {
          "id": "F100006",
          "component": "C3",
          "type": "combine"
        },
        {
          "id": "F7",
          "component": "C3",
          "type": "construction_plane"
        },
        {
          "id": "F8",
          "component": "C3",
          "type": "sketch"
        },
        {
          "id": "F9",
          "component": "C3",
          "type": "extrude"
        },
        {
          "id": "F100009",
          "component": "C3",
          "type": "combine"
        },
        {
          "id": "F10",
          "component": "C3",
          "type": "sketch"
        },
        {
          "id": "F11",
          "component": "C3",
          "type": "extrude"
        },
        {
          "id": "F100011",
          "component": "C3",
          "type": "combine"
        },
        {
          "id": "F12",
          "component": "C3",
          "type": "combine"
        },
        {
          "id": "F13",
          "component": "C3",
          "type": "fillet"
        },
        {
          "id": "F14",
          "component": "C4",
          "type": "sketch"
        },
        {
          "id": "F15",
          "component": "C4",
          "type": "extrude"
        },
        {
          "id": "F16",
          "component": "C4",
          "type": "fillet"
        },
        {
          "id": "F17",
          "component": "C5",
          "type": "sketch"
        },
        {
          "id": "F18",
          "component": "C5",
          "type": "extrude"
        },
        {
          "id": "F19",
          "component": "C5",
          "type": "sketch"
        },
        {
          "id": "F20",
          "component": "C5",
          "type": "extrude"
        },
        {
          "id": "F21",
          "component": "C5",
          "type": "sketch"
        },
        {
          "id": "F22",
          "component": "C5",
          "type": "extrude"
        },
        {
          "id": "F23",
          "component": "C5",
          "type": "sketch"
        },
        {
          "id": "F24",
          "component": "C5",
          "type": "extrude"
        },
        {
          "id": "F25",
          "component": "C5",
          "type": "combine"
        },
        {
          "id": "F26",
          "component": "C5",
          "type": "sketch"
        },
        {
          "id": "F27",
          "component": "C5",
          "type": "extrude"
        },
        {
          "id": "F28",
          "component": "C5",
          "type": "combine"
        },
        {
          "id": "F29",
          "component": "C5",
          "type": "fillet"
        },
        {
          "id": "F30",
          "component": "C6",
          "type": "box"
        },
        {
          "id": "F31",
          "component": "C7",
          "type": "sketch"
        },
        {
          "id": "F32",
          "component": "C7",
          "type": "extrude"
        }
      ]
    }
  }
]
```
