# top-assembly-reopen

Save and reopen the complete assembly, edit one original parameter in the reopened document, then save and reopen the changed assembly.

Source: https://github.com/brainboxemb/catalog.cad.cbpf/tree/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/components/acrylic_letter_clamp

```python
"""Original top dovetail: native draft, feature patterns and final land cuts."""
from cbf import Box, Component, Edges, Linear, Outline, Parameter, Plane, Rectangle, Sketch, Text, Type, cadmath

dovetail_count = Parameter(3, Type.COUNT)
dovetail_draft_ratio = Parameter(0.1, Type.RATIO)
dovetail_edge_land_mm = Parameter(0.5)

def outline(points, radius=None, names=None):
    """Draw a closed section; optionally round each vertex in the sketch."""
    path = Outline(*points[0])
    names = names or [None] * len(points)
    for point, name in zip(points[1:], names[:-1]):
        path.line_to(*point, radius=radius, name=name)
    path.close(radius=radius, name=names[-1])

def build_frame():
    """Round the hooked blank, open the X and cut both rows of drafted sockets."""
    left = [(-33.2,-3.2),(-27,-3.2),(-26,-1.7),(-26,-0.2),
            (-30.2,-0.2),(-30.2,2.7),(-30,3.2),(-30,4.7),
            (-30.2,5.2),(-30.2,10)]
    points = left + [(-x,z) for x,z in reversed(left)] + [(33.2,13),(-33.2,13)]
    with Sketch(Plane.XZ) as profile:
        outline(points)
    blank = profile.extrude(56, centered=True)
    body = blank.fillet(0.2, Edges.around(blank.side),
                        Edges.around(blank.top), Edges.around(blank.bottom))

    tip = 3 * 2**0.5
    side = [(tip,0),(10,-7),(24,-7),(24,7),(10,7)]
    end = [(0,tip),(10,13),(24,13),(24,29),(-24,29),(-24,13),(-10,13)]
    with Sketch(Plane.XY.offset(10)) as openings:
        for points in (side,[(-x,y) for x,y in reversed(side)],
                       end,[(x,-y) for x,y in reversed(end)]):
            outline(points, radius=0.2)
    body = body - openings.extrude(4)
    with Sketch(Plane.XY.offset(-4.2)) as pads:
        Rectangle(70,12)
        Rectangle(70,18).at(y=-23)
        Rectangle(70,18).at(y=23)
    body = body - pads.extrude(11.2)

    # The outer cap is fixed; only the two sloping flanks receive draft.
    # A negative angle widens the socket toward the inside.
    with Sketch(Plane.YZ.offset(34.2)) as profile:
        outline([(-24.15,9.9),(-15.85,9.9),(-17.9,14),(-22.1,14)],
                names=("floor","right_flank","roof","left_flank"))
    seed = profile.extrude(-12.2)
    socket = seed.draft(-cadmath.atan(dovetail_draft_ratio),
                        [seed.face("right_flank"),seed.face("left_flank")],
                        fixed=seed.bottom)
    layout = Linear(dovetail_count, y=40/(dovetail_count-1))
    body = (body - socket).pattern(socket, layout)
    reflected = socket.mirror(Plane.YZ)
    body = (body - reflected).pattern(reflected, layout)

    # The top relief is a separate cut with a vertical land.
    a = 2.1 + (1 + dovetail_edge_land_mm)*0.5
    b = a + 12.2*dovetail_draft_ratio*1.25**0.5
    right = [(34.2,-20-a),(34.2,-20+a),(22,-20+b),(22,-20-b)]
    with Sketch(Plane.XY.offset(13-dovetail_edge_land_mm)) as profile:
        outline(right)
        outline([(-x,y) for x,y in reversed(right)])
    relief = profile.extrude(1+dovetail_edge_land_mm)
    return (body - relief).pattern(relief, layout)

def build_jaw():
    """Round the retaining arm, join drafted keys, then trim the acrylic seat."""
    with Sketch(Plane.XZ) as profile:
        outline([(30.2,13),(33.2,13),(33.2,18.2),(28,18.2),
                 (28,16.2),(30.2,16.2)])
    blank = profile.extrude(54, centered=True)
    arm = blank.fillet(0.2, Edges.around(blank.side),
                       Edges.around(blank.top), Edges.around(blank.bottom))
    neck = 2 + 0.5*(1+dovetail_edge_land_mm)
    shoulder = 13 - 1.5*dovetail_edge_land_mm
    foot = neck + 0.5*(shoulder-10.2)
    with Sketch(Plane.YZ.offset(33.2)) as profile:
        outline([(-20-foot,10.2),(-20+foot,10.2),
                 (-20+neck,shoulder),(-20+neck,13.5),
                 (-20-neck,13.5),(-20-neck,shoulder)],
                names=("floor","right_flank","right_neck","roof",
                       "left_neck","left_flank"))
    seed = profile.extrude(-9.2)
    key = seed.draft(-cadmath.atan(dovetail_draft_ratio),
                     [seed.face(name) for name in ("right_flank","right_neck",
                                                  "left_neck","left_flank")],
                     fixed=seed.bottom)
    arm = (arm + key).pattern(key, Linear(dovetail_count,y=40/(dovetail_count-1)))
    with Sketch(Plane.XY.offset(13)) as trim:
        Rectangle(30.2,54).at(x=15.1)
    return arm - trim.extrude(3)

with Component("Top Dovetail Clamp") as model:
    with Component("Base Frame", color="#50545B"):
        build_frame()
    with Component("Jaw", color="#287CBA") as jaw:
        build_jaw()
    jaw.copy().rotate(z=180)
    with Component("Wooden Slat", color="#C79B65"):
        Box(60,100,10).at(z=5)
    with Component("Acrylic Character", color="#D8E9F0"):
        with Sketch(Plane.XY.offset(13)) as profile:
            Text("H", height=60, font="DejaVu Sans", bold=True).rotate(90)
        profile.extrude(3)
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 75578.52183477054,
    "bounds": [
      [
        -33.2,
        -50,
        -3.2
      ],
      [
        33.2,
        50,
        18.2
      ]
    ],
    "solids": 5,
    "error": null,
    "parts": [
      {
        "name": "Base Frame",
        "volume": 5930.500476294751,
        "bounds": [
          [
            -33.2,
            -28,
            -3.2
          ],
          [
            33.2,
            28,
            13
          ]
        ]
      },
      {
        "name": "Right Jaw",
        "volume": 1638.5942976330045,
        "bounds": [
          [
            24,
            -27,
            10.2
          ],
          [
            33.2,
            27,
            18.2
          ]
        ]
      },
      {
        "name": "Left Jaw",
        "volume": 1638.5942976330045,
        "bounds": [
          [
            -33.2,
            -27,
            10.2
          ],
          [
            -24,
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
    "solids": 5,
    "parts": [
      {
        "volume": 5930.50047627031,
        "bounds": [
          [
            -33.2,
            -28.000000000000014,
            -3.2
          ],
          [
            33.2,
            28.0,
            13.000000000000002
          ]
        ]
      },
      {
        "volume": 1638.5942977706804,
        "bounds": [
          [
            24.0,
            -27.0,
            10.2
          ],
          [
            33.2,
            27.0,
            18.200000000000003
          ]
        ]
      },
      {
        "volume": 1638.5942977706804,
        "bounds": [
          [
            -33.2,
            -27.0,
            10.2
          ],
          [
            -24.0,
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
    "volume": 75578.52183502146,
    "bounds": [
      [
        -33.2,
        -50.0,
        -3.2
      ],
      [
        33.2,
        50.0,
        18.200000000000003
      ]
    ]
  },
  "step_volume": 75578.52183502584,
  "step_fixed_volume": 75578.52183565957,
  "step_integration_error": 7.57045527529389e-12,
  "problem": null,
  "assertions": []
}
```

### Individual assembly solids and interference

```json
{
  "expected": [
    {
      "name": "Base Frame",
      "volume": 5930.500476294751,
      "bounds": [
        [
          -33.2,
          -28,
          -3.2
        ],
        [
          33.2,
          28,
          13
        ]
      ]
    },
    {
      "name": "Right Jaw",
      "volume": 1638.5942976330045,
      "bounds": [
        [
          24,
          -27,
          10.2
        ],
        [
          33.2,
          27,
          18.2
        ]
      ]
    },
    {
      "name": "Left Jaw",
      "volume": 1638.5942976330045,
      "bounds": [
        [
          -33.2,
          -27,
          10.2
        ],
        [
          -24,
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
      "volume": 5930.50047627031,
      "bounds": [
        [
          -33.2,
          -28.000000000000014,
          -3.2
        ],
        [
          33.2,
          28.0,
          13.000000000000002
        ]
      ]
    },
    {
      "volume": 1638.5942977706804,
      "bounds": [
        [
          24.0,
          -27.0,
          10.2
        ],
        [
          33.2,
          27.0,
          18.200000000000003
        ]
      ]
    },
    {
      "volume": 1638.5942977706804,
      "bounds": [
        [
          -33.2,
          -27.0,
          10.2
        ],
        [
          -24.0,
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
      "volume": 5930.500476274047,
      "bounds": [
        [
          -33.20000010000001,
          -28.000000100000022,
          -3.200000000000003
        ],
        [
          33.20000010000002,
          28.000000100000015,
          13.000000100000003
        ]
      ]
    },
    {
      "volume": 1638.5942977710035,
      "bounds": [
        [
          24.0,
          -27.00000010000001,
          10.2
        ],
        [
          33.20000010000002,
          27.000000100000005,
          18.20000010000001
        ]
      ]
    },
    {
      "volume": 1638.5942977710035,
      "bounds": [
        [
          -33.20000010000002,
          -27.000000100000005,
          10.2
        ],
        [
          -24.0,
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
      "first": 4,
      "second": 5,
      "volume": 0.0
    }
  ]
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 75578.52183502146 / 75578.522 | PASS |
| dovetail_count = 2 · [picture](solidcraft/edit-01.png) | 75651.24651692918 / 75651.247 | PASS |

All local probe coordinates and expected values are in result.json.

### Native save and reopen

```json
[
  {
    "state": "nominal-reopened",
    "file": "nominal-reopened.sc",
    "bytes": 767841,
    "measured": {
      "solids": 5,
      "parts": [
        {
          "volume": 5930.50047627031,
          "bounds": [
            [
              -33.2,
              -28.000000000000014,
              -3.2
            ],
            [
              33.2,
              28.0,
              13.000000000000002
            ]
          ]
        },
        {
          "volume": 1638.5942977706804,
          "bounds": [
            [
              24.0,
              -27.0,
              10.2
            ],
            [
              33.2,
              27.0,
              18.200000000000003
            ]
          ]
        },
        {
          "volume": 1638.5942977706804,
          "bounds": [
            [
              -33.2,
              -27.0,
              10.2
            ],
            [
              -24.0,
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
      "volume": 75578.52183502146,
      "bounds": [
        [
          -33.2,
          -50.0,
          -3.2
        ],
        [
          33.2,
          50.0,
          18.200000000000003
        ]
      ]
    },
    "step_volume": 75578.52183502584,
    "step_fixed_volume": 75578.52183565957,
    "step_integration_error": 7.57045527529389e-12,
    "step_solids": 5,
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
        "volume": 5930.500476274047,
        "bounds": [
          [
            -33.20000010000001,
            -28.000000100000022,
            -3.200000000000003
          ],
          [
            33.20000010000002,
            28.000000100000015,
            13.000000100000003
          ]
        ]
      },
      {
        "volume": 1638.5942977710035,
        "bounds": [
          [
            24.0,
            -27.00000010000001,
            10.2
          ],
          [
            33.20000010000002,
            27.000000100000005,
            18.20000010000001
          ]
        ]
      },
      {
        "volume": 1638.5942977710035,
        "bounds": [
          [
            -33.20000010000002,
            -27.000000100000005,
            10.2
          ],
          [
            -24.0,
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
        "first": 4,
        "second": 5,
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
          "name": "Top Dovetail Clamp"
        },
        {
          "id": 3,
          "name": "Base Frame"
        },
        {
          "id": 27,
          "name": "Jaw"
        },
        {
          "id": 40,
          "name": "Wooden Slat"
        },
        {
          "id": 43,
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
          "id": 28,
          "component": 27,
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
          "id": 39,
          "component": 27,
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
          "id": 41,
          "component": 40,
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
          "id": 44,
          "component": 43,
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
          "name": "dovetail_count",
          "expression": "3",
          "unit": ""
        },
        {
          "name": "dovetail_draft_ratio",
          "expression": "0.1",
          "unit": ""
        },
        {
          "name": "dovetail_edge_land_mm",
          "expression": "0.5 mm",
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
          "type": "fillet"
        },
        {
          "id": 8,
          "component": 3,
          "type": "sketch"
        },
        {
          "id": 9,
          "component": 3,
          "type": "extrude"
        },
        {
          "id": 10,
          "component": 3,
          "type": "sketch"
        },
        {
          "id": 11,
          "component": 3,
          "type": "extrude"
        },
        {
          "id": 12,
          "component": 3,
          "type": "sketch"
        },
        {
          "id": 13,
          "component": 3,
          "type": "extrude"
        },
        {
          "id": 14,
          "component": 3,
          "type": "draft"
        },
        {
          "id": 15,
          "component": 3,
          "type": "combine"
        },
        {
          "id": 16,
          "component": 3,
          "type": "pattern"
        },
        {
          "id": 17,
          "component": 3,
          "type": "sketch"
        },
        {
          "id": 18,
          "component": 3,
          "type": "extrude"
        },
        {
          "id": 19,
          "component": 3,
          "type": "draft"
        },
        {
          "id": 20,
          "component": 3,
          "type": "mirror"
        },
        {
          "id": 21,
          "component": 3,
          "type": "remove"
        },
        {
          "id": 22,
          "component": 3,
          "type": "combine"
        },
        {
          "id": 23,
          "component": 3,
          "type": "pattern"
        },
        {
          "id": 24,
          "component": 3,
          "type": "sketch"
        },
        {
          "id": 25,
          "component": 3,
          "type": "extrude"
        },
        {
          "id": 26,
          "component": 3,
          "type": "pattern"
        },
        {
          "id": 29,
          "component": 27,
          "type": "sketch"
        },
        {
          "id": 30,
          "component": 27,
          "type": "extrude"
        },
        {
          "id": 31,
          "component": 27,
          "type": "fillet"
        },
        {
          "id": 32,
          "component": 27,
          "type": "sketch"
        },
        {
          "id": 33,
          "component": 27,
          "type": "extrude"
        },
        {
          "id": 34,
          "component": 27,
          "type": "draft"
        },
        {
          "id": 35,
          "component": 27,
          "type": "combine"
        },
        {
          "id": 36,
          "component": 27,
          "type": "pattern"
        },
        {
          "id": 37,
          "component": 27,
          "type": "sketch"
        },
        {
          "id": 38,
          "component": 27,
          "type": "extrude"
        },
        {
          "id": 42,
          "component": 40,
          "type": "box"
        },
        {
          "id": 45,
          "component": 43,
          "type": "sketch"
        },
        {
          "id": 46,
          "component": 43,
          "type": "extrude"
        }
      ]
    }
  },
  {
    "state": "edited-reopened",
    "file": "edited-reopened.sc",
    "bytes": 737965,
    "measured": {
      "solids": 5,
      "parts": [
        {
          "volume": 6377.086420690084,
          "bounds": [
            [
              -33.2,
              -28.000000000000014,
              -3.2
            ],
            [
              33.2,
              28.0,
              13.000000000000002
            ]
          ]
        },
        {
          "volume": 1451.663666514655,
          "bounds": [
            [
              24.0,
              -27.0,
              10.2
            ],
            [
              33.2,
              27.0,
              18.200000000000003
            ]
          ]
        },
        {
          "volume": 1451.663666514655,
          "bounds": [
            [
              -33.2,
              -27.0,
              10.2
            ],
            [
              -24.0,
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
      "volume": 75651.24651692918,
      "bounds": [
        [
          -33.2,
          -50.0,
          -3.2
        ],
        [
          33.2,
          50.0,
          18.200000000000003
        ]
      ]
    },
    "step_volume": 75651.24651693202,
    "step_fixed_volume": 75651.24651756903,
    "step_integration_error": 7.457879690830968e-12,
    "step_solids": 5,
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
        "volume": 6377.086420692479,
        "bounds": [
          [
            -33.20000010000001,
            -28.000000100000022,
            -3.200000000000003
          ],
          [
            33.20000010000002,
            28.000000100000015,
            13.000000100000003
          ]
        ]
      },
      {
        "volume": 1451.6636665148853,
        "bounds": [
          [
            24.0,
            -27.00000010000001,
            10.2
          ],
          [
            33.20000010000002,
            27.000000100000005,
            18.20000010000001
          ]
        ]
      },
      {
        "volume": 1451.6636665148853,
        "bounds": [
          [
            -33.20000010000002,
            -27.000000100000005,
            10.2
          ],
          [
            -24.0,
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
        "first": 4,
        "second": 5,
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
          "name": "Top Dovetail Clamp"
        },
        {
          "id": 3,
          "name": "Base Frame"
        },
        {
          "id": 27,
          "name": "Jaw"
        },
        {
          "id": 40,
          "name": "Wooden Slat"
        },
        {
          "id": 43,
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
          "id": 28,
          "component": 27,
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
          "id": 39,
          "component": 27,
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
          "id": 41,
          "component": 40,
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
          "id": 44,
          "component": 43,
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
          "name": "dovetail_count",
          "expression": "2",
          "unit": ""
        },
        {
          "name": "dovetail_draft_ratio",
          "expression": "0.1",
          "unit": ""
        },
        {
          "name": "dovetail_edge_land_mm",
          "expression": "0.5 mm",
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
          "type": "fillet"
        },
        {
          "id": 8,
          "component": 3,
          "type": "sketch"
        },
        {
          "id": 9,
          "component": 3,
          "type": "extrude"
        },
        {
          "id": 10,
          "component": 3,
          "type": "sketch"
        },
        {
          "id": 11,
          "component": 3,
          "type": "extrude"
        },
        {
          "id": 12,
          "component": 3,
          "type": "sketch"
        },
        {
          "id": 13,
          "component": 3,
          "type": "extrude"
        },
        {
          "id": 14,
          "component": 3,
          "type": "draft"
        },
        {
          "id": 15,
          "component": 3,
          "type": "combine"
        },
        {
          "id": 16,
          "component": 3,
          "type": "pattern"
        },
        {
          "id": 17,
          "component": 3,
          "type": "sketch"
        },
        {
          "id": 18,
          "component": 3,
          "type": "extrude"
        },
        {
          "id": 19,
          "component": 3,
          "type": "draft"
        },
        {
          "id": 20,
          "component": 3,
          "type": "mirror"
        },
        {
          "id": 21,
          "component": 3,
          "type": "remove"
        },
        {
          "id": 22,
          "component": 3,
          "type": "combine"
        },
        {
          "id": 23,
          "component": 3,
          "type": "pattern"
        },
        {
          "id": 24,
          "component": 3,
          "type": "sketch"
        },
        {
          "id": 25,
          "component": 3,
          "type": "extrude"
        },
        {
          "id": 26,
          "component": 3,
          "type": "pattern"
        },
        {
          "id": 29,
          "component": 27,
          "type": "sketch"
        },
        {
          "id": 30,
          "component": 27,
          "type": "extrude"
        },
        {
          "id": 31,
          "component": 27,
          "type": "fillet"
        },
        {
          "id": 32,
          "component": 27,
          "type": "sketch"
        },
        {
          "id": 33,
          "component": 27,
          "type": "extrude"
        },
        {
          "id": 34,
          "component": 27,
          "type": "draft"
        },
        {
          "id": 35,
          "component": 27,
          "type": "combine"
        },
        {
          "id": 36,
          "component": 27,
          "type": "pattern"
        },
        {
          "id": 37,
          "component": 27,
          "type": "sketch"
        },
        {
          "id": 38,
          "component": 27,
          "type": "extrude"
        },
        {
          "id": 42,
          "component": 40,
          "type": "box"
        },
        {
          "id": 45,
          "component": 43,
          "type": "sketch"
        },
        {
          "id": 46,
          "component": 43,
          "type": "extrude"
        }
      ]
    }
  }
]
```

## mitcad: DOCUMENTED / OPEN

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

Finding: [QF-007-REOPEN](../../findings.md) · documented · raw result: failed

```json
{
  "expected": {
    "volume": 75578.52183477054,
    "bounds": [
      [
        -33.2,
        -50,
        -3.2
      ],
      [
        33.2,
        50,
        18.2
      ]
    ],
    "solids": 5,
    "error": null,
    "parts": [
      {
        "name": "Base Frame",
        "volume": 5930.500476294751,
        "bounds": [
          [
            -33.2,
            -28,
            -3.2
          ],
          [
            33.2,
            28,
            13
          ]
        ]
      },
      {
        "name": "Right Jaw",
        "volume": 1638.5942976330045,
        "bounds": [
          [
            24,
            -27,
            10.2
          ],
          [
            33.2,
            27,
            18.2
          ]
        ]
      },
      {
        "name": "Left Jaw",
        "volume": 1638.5942976330045,
        "bounds": [
          [
            -33.2,
            -27,
            10.2
          ],
          [
            -24,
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
  "measured": null,
  "step_volume": null,
  "step_fixed_volume": null,
  "step_integration_error": null,
  "problem": "/__w/test.cad.cbf/test.cad.cbf/cases/acrylic_letter/top-assembly/model.py:52: MitCAD cannot repeat the step of /__w/test.cad.cbf/test.cad.cbf/cases/acrylic_letter/top-assembly/model.py:52, because it cannot cut or join that shape at once. Use a shape without a hole or a round edge of its own, and make those as steps.",
  "assertions": [
    "ASSERT FAILED: {'problem': '/__w/test.cad.cbf/test.cad.cbf/cases/acrylic_letter/top-assembly/model.py:52: MitCAD cannot repeat the step of /__w/test.cad.cbf/test.cad.cbf/cases/acrylic_letter/top-assembly/model.py:52, because it cannot cut or join that shape at once. Use a shape without a hole or a round edge of its own, and make those as steps.', 'exception': 'NotSupportedError', 'stage': 'build', 'cbf_error': True, 'traceback': None, 'seconds': 0.063}"
  ]
}
```
