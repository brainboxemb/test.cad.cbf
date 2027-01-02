# side-assembly-reopen

Save and reopen the complete assembly, edit one original parameter in the reopened document, then save and reopen the changed assembly.

Source: https://github.com/brainboxemb/catalog.cad.cbpf/tree/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/components/acrylic_letter_clamp

```python
"""Original side-dovetail assembly with linked jaws and native text."""
from cbf import Box, Component, Edges, Outline, Parameter, Plane, Rectangle, Sketch, Text

rail_extension_mm = Parameter(4)
fillet_radius_mm = Parameter(0.2)

def build_frame():
    """Make the complete frame with native final rounds."""
    mouth = 33.2 + rail_extension_mm
    # Original catalog hooked cross-section, with 4 mm raised rail extensions.
    left = [
        (-33.2, -3.2), (-27, -3.2), (-26, -1.7), (-26, -0.2),
        (-30.2, -0.2), (-30.2, 2.7), (-30, 3.2), (-30, 4.7),
        (-30.2, 5.2), (-30.2, 10),
    ]
    right = [(-x, z) for x, z in reversed(left)]
    points = left + right + [
        (33.2, 7), (mouth, 7), (mouth, 15), (33.2, 15),
        (33.2, 13), (-33.2, 13), (-33.2, 15),
        (-mouth, 15), (-mouth, 7), (-33.2, 7),
    ]


    def outline(points):
        """Draw one closed polygon in the current sketch."""
        path = Outline(*points[0])
        for point in points[1:]:
            path.line_to(*point)
        path.close()


    with Sketch(Plane.XZ) as section:
        outline(points)
    blank = section.extrude(56, centered=True)

    # Retain the original X brace and four retaining pads.
    tip = 3 * 2**0.5
    side = [(tip, 0), (10, -7), (24, -7), (24, 7), (10, 7)]
    end = [(0, tip), (10, 13), (24, 13), (24, 29),
           (-24, 29), (-24, 13), (-10, 13)]
    with Sketch(Plane.XY.offset(10)) as openings:
        outline(side)
        outline([(-x, y) for x, y in reversed(side)])
        outline(end)
        outline([(x, -y) for x, y in reversed(end)])
    windows = openings.extrude(4)
    frame = blank - windows

    with Sketch(Plane.XY.offset(-4.2)) as pads:
        Rectangle(90, 12)
        Rectangle(90, 18).at(y=23)
        Rectangle(90, 18).at(y=-23)
    pad_tool = pads.extrude(11.2)
    frame = frame - pad_tool

    # Two longitudinal dovetail sockets, preserving the original flank slope.
    groove = [(mouth - 3, 8.6), (mouth + 1, 11 - 1.4 + 1/3),
              (mouth + 1, 11 + 1.4 - 1/3), (mouth - 3, 13.4)]
    with Sketch(Plane.XZ) as guides:
        outline(groove)
        outline([(-x, z) for x, z in reversed(groove)])
    guide_tool = guides.extrude(58, centered=True)
    frame = frame - guide_tool

    # The original model calls Edges.ALL. Collect the boundary edges of every
    # surviving original and cutter face instead, in a single native operation.
    # The pad cutter's upper cap is inside the frame; all other cutter caps
    # are outside the remaining solid or coincident with an open surface.
    return frame.fillet(
        fillet_radius_mm,
        Edges.around(blank.side),
        Edges.around(blank.top),
        Edges.around(blank.bottom),
        Edges.around(windows.side),
        Edges.around(pad_tool.side),
        Edges.around(pad_tool.top),
        Edges.around(guide_tool.side),
    )

def build_jaw():
    """Make the original rounded retaining jaw."""
    mouth = 33.2 + rail_extension_mm
    face = mouth + 0.2
    root = mouth - 3 + 0.2
    center = 11
    root_half = 2.4 - 0.2 / 3 - 0.2
    neck_half = 1.4 - 0.2 / 3 - 0.2

    with Sketch(Plane.XZ) as section:
        (
            Outline(root, center - root_half)
            .line_to(face, center - neck_half, name="lower_flank")
            .line_to(face + 3, center - neck_half, name="base")
            .line_to(face + 3, 18.2, name="outer")
            .line_to(28, 18.2, name="lip_top")
            .line_to(28, 16.2, name="lip_tip")
            .line_to(face, 16.2, name="lip_bottom")
            .line_to(face, center + neck_half, name="neck")
            .line_to(root, center + root_half, name="upper_flank")
            .close(name="root")
        )

    jaw = section.extrude(54, centered=True)
    # CBF has no all-edge selector at this revision (#78). A nine-sided
    # prism has nine longitudinal edges and eighteen end edges. Select all
    # 27 explicitly in one native fillet; no rounds are omitted.
    names = ("lower_flank", "base", "outer", "lip_top", "lip_tip",
             "lip_bottom", "neck", "upper_flank", "root")
    return jaw.fillet(
        fillet_radius_mm,
        *(Edges.between(jaw.face(a), jaw.face(b))
          for a, b in zip(names, names[1:] + names[:1])),
        *(Edges.between(jaw.face(name), cap)
          for name in names for cap in (jaw.top, jaw.bottom)),
    )

with Component("Acrylic Letter Clamp") as model:
    with Component("Base Frame", color="#50545B"):
        build_frame()
    with Component("Jaw", color="#287CBA") as jaw:
        build_jaw()
    jaw.copy().rotate(z=180)
    with Component("Wooden Slat", color="#C79B65"):
        Box(60, 100, 10).at(z=5)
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
    "volume": 81721.64485073001,
    "bounds": [
      [
        -40.4,
        -50,
        -3.2
      ],
      [
        40.4,
        50,
        18.2
      ]
    ],
    "solids": 5,
    "error": null,
    "parts": [
      {
        "name": "Base Frame",
        "volume": 9568.360122086493,
        "bounds": [
          [
            -37.2,
            -28,
            -3.2
          ],
          [
            37.2,
            28,
            15
          ]
        ]
      },
      {
        "name": "Right Jaw",
        "volume": 2891.225982716869,
        "bounds": [
          [
            28,
            -27,
            8.944151844011227
          ],
          [
            40.4,
            27,
            18.2
          ]
        ]
      },
      {
        "name": "Left Jaw",
        "volume": 2891.225982716869,
        "bounds": [
          [
            -40.4,
            -27,
            8.944151844011227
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
    "solids": 5,
    "parts": [
      {
        "volume": 9568.360121831987,
        "bounds": [
          [
            -37.2,
            -28.000000000000014,
            -3.200000000000003
          ],
          [
            37.2,
            28.000000000000004,
            15.000000000000004
          ]
        ]
      },
      {
        "volume": 2891.2259827025796,
        "bounds": [
          [
            28.0,
            -27.000000000000007,
            8.944151844011555
          ],
          [
            40.4,
            27.000000000000004,
            18.2
          ]
        ]
      },
      {
        "volume": 2891.2259827025796,
        "bounds": [
          [
            -40.4,
            -27.000000000000004,
            8.944151844011555
          ],
          [
            -28.0,
            27.000000000000007,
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
    "volume": 81721.64485044693,
    "bounds": [
      [
        -40.4,
        -50.0,
        -3.200000000000003
      ],
      [
        40.4,
        50.0,
        18.2
      ]
    ]
  },
  "step_volume": 81721.6448504469,
  "step_fixed_volume": 81721.64485165833,
  "step_integration_error": 8.923511830405436e-11,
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
      "volume": 9568.360122086493,
      "bounds": [
        [
          -37.2,
          -28,
          -3.2
        ],
        [
          37.2,
          28,
          15
        ]
      ]
    },
    {
      "name": "Right Jaw",
      "volume": 2891.225982716869,
      "bounds": [
        [
          28,
          -27,
          8.944151844011227
        ],
        [
          40.4,
          27,
          18.2
        ]
      ]
    },
    {
      "name": "Left Jaw",
      "volume": 2891.225982716869,
      "bounds": [
        [
          -40.4,
          -27,
          8.944151844011227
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
      "volume": 9568.360121831987,
      "bounds": [
        [
          -37.2,
          -28.000000000000014,
          -3.200000000000003
        ],
        [
          37.2,
          28.000000000000004,
          15.000000000000004
        ]
      ]
    },
    {
      "volume": 2891.2259827025796,
      "bounds": [
        [
          28.0,
          -27.000000000000007,
          8.944151844011555
        ],
        [
          40.4,
          27.000000000000004,
          18.2
        ]
      ]
    },
    {
      "volume": 2891.2259827025796,
      "bounds": [
        [
          -40.4,
          -27.000000000000004,
          8.944151844011555
        ],
        [
          -28.0,
          27.000000000000007,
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
      "volume": 9568.36012183196,
      "bounds": [
        [
          -37.200000100000025,
          -28.000000100000026,
          -3.200000100000002
        ],
        [
          37.200000100000025,
          28.000000100000015,
          15.000000100000003
        ]
      ]
    },
    {
      "volume": 2891.225982702579,
      "bounds": [
        [
          27.999999899999988,
          -27.00000010000001,
          8.944151744011558
        ],
        [
          40.40000010000001,
          27.00000010000001,
          18.20000010000001
        ]
      ]
    },
    {
      "volume": 2891.225982702579,
      "bounds": [
        [
          -40.40000010000001,
          -27.00000010000001,
          8.944151744011558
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
| As built | 81721.64485044693 / 81721.645 | PASS |
| rail_extension_mm = 5 mm · [picture](solidcraft/edit-01.png) | 82833.5075052715 / 82833.508 | PASS |

All local probe coordinates and expected values are in result.json.

### Native save and reopen

```json
[
  {
    "state": "nominal-reopened",
    "file": "nominal-reopened.sc",
    "bytes": 385830,
    "measured": {
      "solids": 5,
      "parts": [
        {
          "volume": 9568.360121831987,
          "bounds": [
            [
              -37.2,
              -28.000000000000014,
              -3.200000000000003
            ],
            [
              37.2,
              28.000000000000004,
              15.000000000000004
            ]
          ]
        },
        {
          "volume": 2891.2259827025796,
          "bounds": [
            [
              28.0,
              -27.000000000000007,
              8.944151844011555
            ],
            [
              40.4,
              27.000000000000004,
              18.2
            ]
          ]
        },
        {
          "volume": 2891.2259827025796,
          "bounds": [
            [
              -40.4,
              -27.000000000000004,
              8.944151844011555
            ],
            [
              -28.0,
              27.000000000000007,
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
      "volume": 81721.64485044693,
      "bounds": [
        [
          -40.4,
          -50.0,
          -3.200000000000003
        ],
        [
          40.4,
          50.0,
          18.2
        ]
      ]
    },
    "step_volume": 81721.6448504469,
    "step_fixed_volume": 81721.64485165833,
    "step_integration_error": 8.923511830405436e-11,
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
        "volume": 9568.36012183196,
        "bounds": [
          [
            -37.200000100000025,
            -28.000000100000026,
            -3.200000100000002
          ],
          [
            37.200000100000025,
            28.000000100000015,
            15.000000100000003
          ]
        ]
      },
      {
        "volume": 2891.225982702579,
        "bounds": [
          [
            27.999999899999988,
            -27.00000010000001,
            8.944151744011558
          ],
          [
            40.40000010000001,
            27.00000010000001,
            18.20000010000001
          ]
        ]
      },
      {
        "volume": 2891.225982702579,
        "bounds": [
          [
            -40.40000010000001,
            -27.00000010000001,
            8.944151744011558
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
          "name": "Acrylic Letter Clamp"
        },
        {
          "id": 3,
          "name": "Base Frame"
        },
        {
          "id": 15,
          "name": "Jaw"
        },
        {
          "id": 21,
          "name": "Wooden Slat"
        },
        {
          "id": 24,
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
          "id": 16,
          "component": 15,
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
          "id": 20,
          "component": 15,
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
          "id": 22,
          "component": 21,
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
          "id": 25,
          "component": 24,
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
          "name": "rail_extension_mm",
          "expression": "4 mm",
          "unit": "mm"
        },
        {
          "name": "fillet_radius_mm",
          "expression": "0.2 mm",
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
          "type": "combine"
        },
        {
          "id": 14,
          "component": 3,
          "type": "fillet"
        },
        {
          "id": 17,
          "component": 15,
          "type": "sketch"
        },
        {
          "id": 18,
          "component": 15,
          "type": "extrude"
        },
        {
          "id": 19,
          "component": 15,
          "type": "fillet"
        },
        {
          "id": 23,
          "component": 21,
          "type": "box"
        },
        {
          "id": 26,
          "component": 24,
          "type": "sketch"
        },
        {
          "id": 27,
          "component": 24,
          "type": "extrude"
        }
      ]
    }
  },
  {
    "state": "edited-reopened",
    "file": "edited-reopened.sc",
    "bytes": 386783,
    "measured": {
      "solids": 5,
      "parts": [
        {
          "volume": 10464.291449244272,
          "bounds": [
            [
              -38.2,
              -28.000000000000014,
              -3.200000000000003
            ],
            [
              38.2,
              28.000000000000004,
              15.000000000000004
            ]
          ]
        },
        {
          "volume": 2999.1916464087226,
          "bounds": [
            [
              28.0,
              -27.000000000000007,
              8.944151844011554
            ],
            [
              41.4,
              27.000000000000004,
              18.2
            ]
          ]
        },
        {
          "volume": 2999.1916464087226,
          "bounds": [
            [
              -41.4,
              -27.000000000000004,
              8.944151844011554
            ],
            [
              -28.0,
              27.000000000000007,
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
      "volume": 82833.5075052715,
      "bounds": [
        [
          -41.4,
          -50.0,
          -3.200000000000003
        ],
        [
          41.4,
          50.0,
          18.2
        ]
      ]
    },
    "step_volume": 82833.50750527147,
    "step_fixed_volume": 82833.50750647187,
    "step_integration_error": 8.923570553946399e-11,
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
        "volume": 10464.291449244247,
        "bounds": [
          [
            -38.200000100000025,
            -28.000000100000026,
            -3.200000100000002
          ],
          [
            38.200000100000025,
            28.000000100000015,
            15.000000100000003
          ]
        ]
      },
      {
        "volume": 2999.1916464087235,
        "bounds": [
          [
            27.999999899999988,
            -27.00000010000001,
            8.944151744011558
          ],
          [
            41.40000010000002,
            27.000000100000005,
            18.20000010000001
          ]
        ]
      },
      {
        "volume": 2999.1916464087235,
        "bounds": [
          [
            -41.40000010000002,
            -27.000000100000005,
            8.944151744011558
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
          "name": "Acrylic Letter Clamp"
        },
        {
          "id": 3,
          "name": "Base Frame"
        },
        {
          "id": 15,
          "name": "Jaw"
        },
        {
          "id": 21,
          "name": "Wooden Slat"
        },
        {
          "id": 24,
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
          "id": 16,
          "component": 15,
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
          "id": 20,
          "component": 15,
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
          "id": 22,
          "component": 21,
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
          "id": 25,
          "component": 24,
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
          "name": "rail_extension_mm",
          "expression": "5 mm",
          "unit": "mm"
        },
        {
          "name": "fillet_radius_mm",
          "expression": "0.2 mm",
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
          "type": "combine"
        },
        {
          "id": 14,
          "component": 3,
          "type": "fillet"
        },
        {
          "id": 17,
          "component": 15,
          "type": "sketch"
        },
        {
          "id": 18,
          "component": 15,
          "type": "extrude"
        },
        {
          "id": 19,
          "component": 15,
          "type": "fillet"
        },
        {
          "id": 23,
          "component": 21,
          "type": "box"
        },
        {
          "id": 26,
          "component": 24,
          "type": "sketch"
        },
        {
          "id": 27,
          "component": 24,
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
    "volume": 81721.64485073001,
    "bounds": [
      [
        -40.4,
        -50,
        -3.2
      ],
      [
        40.4,
        50,
        18.2
      ]
    ],
    "solids": 5,
    "error": null,
    "parts": [
      {
        "name": "Base Frame",
        "volume": 9568.360122086493,
        "bounds": [
          [
            -37.2,
            -28,
            -3.2
          ],
          [
            37.2,
            28,
            15
          ]
        ]
      },
      {
        "name": "Right Jaw",
        "volume": 2891.225982716869,
        "bounds": [
          [
            28,
            -27,
            8.944151844011227
          ],
          [
            40.4,
            27,
            18.2
          ]
        ]
      },
      {
        "name": "Left Jaw",
        "volume": 2891.225982716869,
        "bounds": [
          [
            -40.4,
            -27,
            8.944151844011227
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
    "solids": 5,
    "parts": [
      {
        "volume": 9568.360121831975,
        "bounds": [
          [
            -37.2,
            -28.0,
            -3.2
          ],
          [
            37.2,
            28.0,
            15.0
          ]
        ]
      },
      {
        "volume": 2891.2259827025796,
        "bounds": [
          [
            28.0,
            -27.000000000000007,
            8.944151844011557
          ],
          [
            40.400000000000006,
            27.0,
            18.2
          ]
        ]
      },
      {
        "volume": 2891.2259827025796,
        "bounds": [
          [
            -40.400000000000006,
            -27.0,
            8.944151844011557
          ],
          [
            -28.0,
            27.000000000000007,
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
    "volume": 81721.64485044692,
    "bounds": [
      [
        -40.400000000000006,
        -50.0,
        -3.2
      ],
      [
        40.400000000000006,
        50.0,
        18.2
      ]
    ]
  },
  "step_volume": 81721.64485044658,
  "step_fixed_volume": 81721.64485044652,
  "step_integration_error": 1.661404231195533e-14,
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
      "volume": 9568.360122086493,
      "bounds": [
        [
          -37.2,
          -28,
          -3.2
        ],
        [
          37.2,
          28,
          15
        ]
      ]
    },
    {
      "name": "Right Jaw",
      "volume": 2891.225982716869,
      "bounds": [
        [
          28,
          -27,
          8.944151844011227
        ],
        [
          40.4,
          27,
          18.2
        ]
      ]
    },
    {
      "name": "Left Jaw",
      "volume": 2891.225982716869,
      "bounds": [
        [
          -40.4,
          -27,
          8.944151844011227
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
      "volume": 9568.360121831975,
      "bounds": [
        [
          -37.2,
          -28.0,
          -3.2
        ],
        [
          37.2,
          28.0,
          15.0
        ]
      ]
    },
    {
      "volume": 2891.2259827025796,
      "bounds": [
        [
          28.0,
          -27.000000000000007,
          8.944151844011557
        ],
        [
          40.400000000000006,
          27.0,
          18.2
        ]
      ]
    },
    {
      "volume": 2891.2259827025796,
      "bounds": [
        [
          -40.400000000000006,
          -27.0,
          8.944151844011557
        ],
        [
          -28.0,
          27.000000000000007,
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
      "volume": 9568.3601218312,
      "bounds": [
        [
          -37.2,
          -28.0000001,
          -3.2
        ],
        [
          37.2,
          28.0000001,
          15.0
        ]
      ]
    },
    {
      "volume": 2891.225982702741,
      "bounds": [
        [
          28.0,
          -27.0000001,
          8.944151844012001
        ],
        [
          40.400000000000006,
          27.0,
          18.2
        ]
      ]
    },
    {
      "volume": 2891.225982702741,
      "bounds": [
        [
          -40.400000000000006,
          -27.0,
          8.944151844012001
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
| As built | 81721.64485044692 / 81721.645 | PASS |
| rail_extension_mm = 5 mm · [picture](mitcad/edit-01.png) | 82833.50750527147 / 82833.508 | PASS |

All local probe coordinates and expected values are in result.json.

### Native save and reopen

```json
[
  {
    "state": "nominal-reopened",
    "file": "nominal-reopened.mitcad",
    "bytes": 141858,
    "measured": {
      "solids": 5,
      "parts": [
        {
          "volume": 9568.360121831975,
          "bounds": [
            [
              -37.2,
              -28.0,
              -3.2
            ],
            [
              37.2,
              28.0,
              15.0
            ]
          ]
        },
        {
          "volume": 2891.2259827025796,
          "bounds": [
            [
              28.0,
              -27.000000000000007,
              8.944151844011557
            ],
            [
              40.400000000000006,
              27.0,
              18.2
            ]
          ]
        },
        {
          "volume": 2891.2259827025796,
          "bounds": [
            [
              -40.400000000000006,
              -27.0,
              8.944151844011557
            ],
            [
              -28.0,
              27.000000000000007,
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
      "volume": 81721.64485044692,
      "bounds": [
        [
          -40.400000000000006,
          -50.0,
          -3.2
        ],
        [
          40.400000000000006,
          50.0,
          18.2
        ]
      ]
    },
    "step_volume": 81721.64485044658,
    "step_fixed_volume": 81721.64485044652,
    "step_integration_error": 1.661404231195533e-14,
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
        "volume": 9568.3601218312,
        "bounds": [
          [
            -37.2,
            -28.0000001,
            -3.2
          ],
          [
            37.2,
            28.0000001,
            15.0
          ]
        ]
      },
      {
        "volume": 2891.225982702741,
        "bounds": [
          [
            28.0,
            -27.0000001,
            8.944151844012001
          ],
          [
            40.400000000000006,
            27.0,
            18.2
          ]
        ]
      },
      {
        "volume": 2891.225982702741,
        "bounds": [
          [
            -40.400000000000006,
            -27.0,
            8.944151844012001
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
      "format": "mitcad",
      "root_id": "C0",
      "components": [
        {
          "id": "C2",
          "name": "Acrylic Letter Clamp"
        },
        {
          "id": "C3",
          "name": "Base Frame"
        },
        {
          "id": "C4",
          "name": "Jaw"
        },
        {
          "id": "C5",
          "name": "Wooden Slat"
        },
        {
          "id": "C6",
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
          "id": "O5",
          "component": "C4",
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
        }
      ],
      "parameters": [
        {
          "name": "rail_extension_mm",
          "expression": "4 mm",
          "unit": "mm"
        },
        {
          "name": "fillet_radius_mm",
          "expression": "0.2 mm",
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
          "type": "sketch"
        },
        {
          "id": "F8",
          "component": "C3",
          "type": "extrude"
        },
        {
          "id": "F100008",
          "component": "C3",
          "type": "combine"
        },
        {
          "id": "F9",
          "component": "C3",
          "type": "combine"
        },
        {
          "id": "F10",
          "component": "C3",
          "type": "fillet"
        },
        {
          "id": "F11",
          "component": "C4",
          "type": "sketch"
        },
        {
          "id": "F12",
          "component": "C4",
          "type": "extrude"
        },
        {
          "id": "F13",
          "component": "C4",
          "type": "fillet"
        },
        {
          "id": "F14",
          "component": "C5",
          "type": "box"
        },
        {
          "id": "F15",
          "component": "C6",
          "type": "sketch"
        },
        {
          "id": "F16",
          "component": "C6",
          "type": "extrude"
        }
      ]
    }
  },
  {
    "state": "edited-reopened",
    "file": "edited-reopened.mitcad",
    "bytes": 141858,
    "measured": {
      "solids": 5,
      "parts": [
        {
          "volume": 10464.291449244238,
          "bounds": [
            [
              -38.2,
              -28.0,
              -3.2
            ],
            [
              38.2,
              28.0,
              15.0
            ]
          ]
        },
        {
          "volume": 2999.191646408721,
          "bounds": [
            [
              28.0,
              -27.000000000000007,
              8.944151844011557
            ],
            [
              41.39999999999999,
              27.0,
              18.2
            ]
          ]
        },
        {
          "volume": 2999.191646408721,
          "bounds": [
            [
              -41.39999999999999,
              -27.0,
              8.944151844011557
            ],
            [
              -28.0,
              27.000000000000007,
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
      "volume": 82833.50750527147,
      "bounds": [
        [
          -41.39999999999999,
          -50.0,
          -3.2
        ],
        [
          41.39999999999999,
          50.0,
          18.2
        ]
      ]
    },
    "step_volume": 82833.50750527113,
    "step_fixed_volume": 82833.50750527109,
    "step_integration_error": 1.661404231195533e-14,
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
        "volume": 10464.29144924342,
        "bounds": [
          [
            -38.2,
            -28.0000001,
            -3.2
          ],
          [
            38.2,
            28.0000001,
            15.0
          ]
        ]
      },
      {
        "volume": 2999.1916464089136,
        "bounds": [
          [
            28.0,
            -27.0000001,
            8.944151844012001
          ],
          [
            41.400000000000006,
            27.0,
            18.2
          ]
        ]
      },
      {
        "volume": 2999.1916464089136,
        "bounds": [
          [
            -41.400000000000006,
            -27.0,
            8.944151844012001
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
      "format": "mitcad",
      "root_id": "C0",
      "components": [
        {
          "id": "C2",
          "name": "Acrylic Letter Clamp"
        },
        {
          "id": "C3",
          "name": "Base Frame"
        },
        {
          "id": "C4",
          "name": "Jaw"
        },
        {
          "id": "C5",
          "name": "Wooden Slat"
        },
        {
          "id": "C6",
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
          "id": "O5",
          "component": "C4",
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
        }
      ],
      "parameters": [
        {
          "name": "rail_extension_mm",
          "expression": "5 mm",
          "unit": "mm"
        },
        {
          "name": "fillet_radius_mm",
          "expression": "0.2 mm",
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
          "type": "sketch"
        },
        {
          "id": "F8",
          "component": "C3",
          "type": "extrude"
        },
        {
          "id": "F100008",
          "component": "C3",
          "type": "combine"
        },
        {
          "id": "F9",
          "component": "C3",
          "type": "combine"
        },
        {
          "id": "F10",
          "component": "C3",
          "type": "fillet"
        },
        {
          "id": "F11",
          "component": "C4",
          "type": "sketch"
        },
        {
          "id": "F12",
          "component": "C4",
          "type": "extrude"
        },
        {
          "id": "F13",
          "component": "C4",
          "type": "fillet"
        },
        {
          "id": "F14",
          "component": "C5",
          "type": "box"
        },
        {
          "id": "F15",
          "component": "C6",
          "type": "sketch"
        },
        {
          "id": "F16",
          "component": "C6",
          "type": "extrude"
        }
      ]
    }
  }
]
```
