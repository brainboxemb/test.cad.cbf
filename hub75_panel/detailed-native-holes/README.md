# detailed-native-holes

Complete fixed housing with original ordered supports and bore geometry.

Source: https://github.com/brainboxemb/catalog.cad.cbpf/tree/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/components/hub75_panel/

```python
"""Fixed measured HUB75 panel, detailed-native-holes construction."""
from math import atan, degrees, sqrt

from cbf import (Anchor, Box, Component, Counterbore, Cylinder, Outline,
                 Plane, Sketch, TaperedBox, this)

WIDTH = 159.7
HEIGHT = 319.71
DEPTH = 14.5
FRONT = 2
INSET = 1.25
SIDE_SCALE = 0.998125
END_SCALE = 0.999094
MOUNTS = [(x,y) for x in (-72,72) for y in (-152,0,152)]
BOSSES = [(-72,-141),(72,-141),(72,11),(-72,-11),(-72,141),(72,141)]


def cylinder(d,h,x,y,z):
    """Cylinder with its lower end at the measured panel datum."""
    return Cylinder(d=d,h=h,anchor=Anchor.BOTTOM).at(x=x,y=y,z=z)


def polygon(points):
    """Draw a closed measured outline inside the current sketch."""
    path = Outline(*points[0])
    for point in points[1:]:
        path.line_to(*point)
    path.close()


def bay(bottom,top):
    """One exact electronics bay with four arcs and two central notches."""
    radius = 5*WIDTH/160
    inner = WIDTH/2-12.5*SIDE_SCALE
    t = inner-radius
    n = 15*WIDTH/160
    d = 3*HEIGHT/320
    q = radius/sqrt(2)
    (Outline(-t,bottom).line_to(-n-d,bottom).line_to(-n,bottom-d)
     .line_to(n,bottom-d).line_to(n+d,bottom).line_to(t,bottom)
     .arc_to(inner,bottom+radius,through=(t+q,bottom+radius-q))
     .line_to(inner,top-radius).arc_to(t,top,through=(t+q,top-radius+q))
     .line_to(n+d,top).line_to(n,top+d).line_to(-n,top+d)
     .line_to(-n-d,top).line_to(-t,top)
     .arc_to(-inner,top-radius,through=(-t-q,top-radius+q))
     .line_to(-inner,bottom+radius)
     .arc_to(-t,bottom,through=(-t-q,bottom+radius-q)).close())


def build_housing():
    """Preserve the original relief, join, recess and drill order."""
    front = Box(WIDTH,HEIGHT,FRONT,anchor=Anchor.BOTTOM)
    upper = Box(WIDTH,HEIGHT,DEPTH-FRONT,anchor=Anchor.BOTTOM)
    upper = upper.draft(degrees(atan(INSET/(DEPTH-FRONT))),this.side,
                        fixed=this.bottom).move(z=FRONT)
    body = front+upper
    end = 10.75*END_SCALE
    bar = 10*END_SCALE
    half = HEIGHT/2
    with Sketch(Plane.XY.offset(DEPTH)) as bays:
        for bottom,top in ((-half+end,-half/2-bar),(-half/2+bar,-bar),
                           (bar,half/2-bar),(half/2+bar,half-end)):
            bay(bottom,top)
    body = body-bays.extrude(FRONT-DEPTH)
    tubes = []
    for x,y in MOUNTS:
        body = body.hole(upper.top,d=10,at=(x,y),depth=0.8)
        tube = cylinder(8.5,13,x,y,FRONT)
        body = body+tube
        tubes.append(tube)
    for x,y in BOSSES:
        boss = cylinder(14,12.5,x,y,FRONT)
        body = body+boss
        body = body.hole(boss.top,d=2.5,depth=12.5,head=Counterbore(10,depth=2.5))
    for x,y in ((75,110),(-75,-110)):
        body = body+cylinder(3,3,x,y,DEPTH)
    for tube in tubes:
        body = body.hole(tube.top,d=3,depth=13)
    # Retain the source's side trims after all overlapping supports.
    for sign in (-1,1):
        with Sketch(Plane.XZ) as trim:
            polygon([(sign*WIDTH/2,FRONT),(sign*(WIDTH/2-INSET),DEPTH),
                     (sign*(WIDTH/2+5),DEPTH),(sign*(WIDTH/2+5),FRONT)])
        body = body-trim.extrude(HEIGHT+2,centered=True)
    return body


def add_details():
    """Three separate connector envelopes and four printed direction marks."""
    for y in (-113.5,113.5):
        connector = Box(27.9,9.5,10.64,anchor=Anchor.BOTTOM).at(y=y,z=2.63)
        recess = Box(21.762,5.89,0.8,anchor=Anchor.BOTTOM).at(y=y,z=12.87)
        connector-recess
    Box(13,20,7,anchor=Anchor.BOTTOM).at(
        x=WIDTH*(0.5-53/160),y=HEIGHT*(128/320-0.5),z=3)
    low = (10.75*END_SCALE+HEIGHT/4-10*END_SCALE)/2-HEIGHT/2
    right = WIDTH/2-12.5*SIDE_SCALE-21
    down = [(-1.68,7.56),(1.68,7.56),(1.68,-2.1),(4.2,-2.1),
            (0,-7.56),(-4.2,-2.1),(-1.68,-2.1)]
    arrow = [(-9,-2),(-9,2),(2.5,2),(2.5,5),(9,0),(2.5,-5),(2.5,-2)]
    for points,x,y in ((down,-38,113.5),(down,-38,low),
                       (arrow,right,HEIGHT/8),(arrow,right,low)):
        with Sketch(Plane.XY.offset(FRONT)) as mark:
            polygon([(a+x,b+y) for a,b in points])
        mark.extrude(0.1)

with Component("Hub75Panel",color="#B8B8B8") as model:
    build_housing()
    add_details()
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 329208.565465855,
    "bounds": [
      [
        -79.85,
        -159.855,
        0
      ],
      [
        79.85,
        159.855,
        17.5
      ]
    ],
    "solids": 8,
    "error": null,
    "parts": [
      {
        "name": "Housing",
        "volume": 321824.066089855,
        "bounds": [
          [
            -79.85,
            -159.855,
            0
          ],
          [
            79.85,
            159.855,
            17.5
          ]
        ]
      },
      {
        "name": "Data lower",
        "volume": 2768.860728,
        "bounds": [
          [
            -13.95,
            -118.25,
            2.63
          ],
          [
            13.95,
            -108.75,
            13.27
          ]
        ]
      },
      {
        "name": "Data upper",
        "volume": 2768.860728,
        "bounds": [
          [
            -13.95,
            108.75,
            2.63
          ],
          [
            13.95,
            118.25,
            13.27
          ]
        ]
      },
      {
        "name": "Power",
        "volume": 1820,
        "bounds": [
          [
            20.449375,
            -41.971,
            3
          ],
          [
            33.449375,
            -21.971,
            10
          ]
        ]
      },
      {
        "name": "Down upper",
        "volume": 5.53896,
        "bounds": [
          [
            -42.2,
            105.94,
            2
          ],
          [
            -33.8,
            121.06,
            2.1
          ]
        ]
      },
      {
        "name": "Down lower",
        "volume": 5.53896,
        "bounds": [
          [
            -42.2,
            -127.07658975,
            2
          ],
          [
            -33.8,
            -111.95658975,
            2.1
          ]
        ]
      },
      {
        "name": "Right upper",
        "volume": 7.85,
        "bounds": [
          [
            37.3734375,
            34.96375,
            2
          ],
          [
            55.3734375,
            44.96375,
            2.1
          ]
        ]
      },
      {
        "name": "Right lower",
        "volume": 7.85,
        "bounds": [
          [
            37.3734375,
            -124.51658975,
            2
          ],
          [
            55.3734375,
            -114.51658975,
            2.1
          ]
        ]
      }
    ]
  },
  "measured": {
    "solids": 8,
    "parts": [
      {
        "volume": 321824.0660898555,
        "bounds": [
          [
            -79.85,
            -159.855,
            0.0
          ],
          [
            79.85,
            159.855,
            17.5
          ]
        ]
      },
      {
        "volume": 2768.8607279999997,
        "bounds": [
          [
            -13.95,
            -118.25,
            2.63
          ],
          [
            13.95,
            -108.75,
            13.27
          ]
        ]
      },
      {
        "volume": 2768.8607279999997,
        "bounds": [
          [
            -13.95,
            108.75,
            2.63
          ],
          [
            13.95,
            118.25,
            13.27
          ]
        ]
      },
      {
        "volume": 1820.0000000000005,
        "bounds": [
          [
            20.449375,
            -41.971,
            3.0
          ],
          [
            33.449375,
            -21.970999999999997,
            10.0
          ]
        ]
      },
      {
        "volume": 5.538960000000008,
        "bounds": [
          [
            -42.2,
            105.94,
            2.0
          ],
          [
            -33.8,
            121.06,
            2.1
          ]
        ]
      },
      {
        "volume": 5.538960000000002,
        "bounds": [
          [
            -42.2,
            -127.07658975,
            2.0
          ],
          [
            -33.8,
            -111.95658975,
            2.1
          ]
        ]
      },
      {
        "volume": 7.850000000000006,
        "bounds": [
          [
            37.3734375,
            34.96375,
            2.0
          ],
          [
            55.3734375,
            44.96375,
            2.1
          ]
        ]
      },
      {
        "volume": 7.850000000000006,
        "bounds": [
          [
            37.3734375,
            -124.51658975,
            2.0
          ],
          [
            55.3734375,
            -114.51658975,
            2.1
          ]
        ]
      }
    ],
    "volume": 329208.5654658555,
    "bounds": [
      [
        -79.85,
        -159.855,
        0.0
      ],
      [
        79.85,
        159.855,
        17.5
      ]
    ]
  },
  "step_volume": 329208.56546585565,
  "step_fixed_volume": 329208.56546585576,
  "step_integration_error": 2.306962328954786e-15,
  "problem": null,
  "assertions": []
}
```

### Individual assembly solids and interference

```json
{
  "expected": [
    {
      "name": "Housing",
      "volume": 321824.066089855,
      "bounds": [
        [
          -79.85,
          -159.855,
          0
        ],
        [
          79.85,
          159.855,
          17.5
        ]
      ]
    },
    {
      "name": "Data lower",
      "volume": 2768.860728,
      "bounds": [
        [
          -13.95,
          -118.25,
          2.63
        ],
        [
          13.95,
          -108.75,
          13.27
        ]
      ]
    },
    {
      "name": "Data upper",
      "volume": 2768.860728,
      "bounds": [
        [
          -13.95,
          108.75,
          2.63
        ],
        [
          13.95,
          118.25,
          13.27
        ]
      ]
    },
    {
      "name": "Power",
      "volume": 1820,
      "bounds": [
        [
          20.449375,
          -41.971,
          3
        ],
        [
          33.449375,
          -21.971,
          10
        ]
      ]
    },
    {
      "name": "Down upper",
      "volume": 5.53896,
      "bounds": [
        [
          -42.2,
          105.94,
          2
        ],
        [
          -33.8,
          121.06,
          2.1
        ]
      ]
    },
    {
      "name": "Down lower",
      "volume": 5.53896,
      "bounds": [
        [
          -42.2,
          -127.07658975,
          2
        ],
        [
          -33.8,
          -111.95658975,
          2.1
        ]
      ]
    },
    {
      "name": "Right upper",
      "volume": 7.85,
      "bounds": [
        [
          37.3734375,
          34.96375,
          2
        ],
        [
          55.3734375,
          44.96375,
          2.1
        ]
      ]
    },
    {
      "name": "Right lower",
      "volume": 7.85,
      "bounds": [
        [
          37.3734375,
          -124.51658975,
          2
        ],
        [
          55.3734375,
          -114.51658975,
          2.1
        ]
      ]
    }
  ],
  "native": [
    {
      "volume": 321824.0660898555,
      "bounds": [
        [
          -79.85,
          -159.855,
          0.0
        ],
        [
          79.85,
          159.855,
          17.5
        ]
      ]
    },
    {
      "volume": 2768.8607279999997,
      "bounds": [
        [
          -13.95,
          -118.25,
          2.63
        ],
        [
          13.95,
          -108.75,
          13.27
        ]
      ]
    },
    {
      "volume": 2768.8607279999997,
      "bounds": [
        [
          -13.95,
          108.75,
          2.63
        ],
        [
          13.95,
          118.25,
          13.27
        ]
      ]
    },
    {
      "volume": 1820.0000000000005,
      "bounds": [
        [
          20.449375,
          -41.971,
          3.0
        ],
        [
          33.449375,
          -21.970999999999997,
          10.0
        ]
      ]
    },
    {
      "volume": 5.538960000000008,
      "bounds": [
        [
          -42.2,
          105.94,
          2.0
        ],
        [
          -33.8,
          121.06,
          2.1
        ]
      ]
    },
    {
      "volume": 5.538960000000002,
      "bounds": [
        [
          -42.2,
          -127.07658975,
          2.0
        ],
        [
          -33.8,
          -111.95658975,
          2.1
        ]
      ]
    },
    {
      "volume": 7.850000000000006,
      "bounds": [
        [
          37.3734375,
          34.96375,
          2.0
        ],
        [
          55.3734375,
          44.96375,
          2.1
        ]
      ]
    },
    {
      "volume": 7.850000000000006,
      "bounds": [
        [
          37.3734375,
          -124.51658975,
          2.0
        ],
        [
          55.3734375,
          -114.51658975,
          2.1
        ]
      ]
    }
  ],
  "step": [
    {
      "volume": 2768.860728,
      "bounds": [
        [
          -13.95,
          -118.25,
          2.63
        ],
        [
          13.95,
          -108.75,
          13.27
        ]
      ]
    },
    {
      "volume": 2768.8607280000006,
      "bounds": [
        [
          -13.95,
          108.75,
          2.63
        ],
        [
          13.95,
          118.25,
          13.27
        ]
      ]
    },
    {
      "volume": 1820.0000000000005,
      "bounds": [
        [
          20.449375,
          -41.971,
          3.0
        ],
        [
          33.449375,
          -21.970999999999997,
          10.0
        ]
      ]
    },
    {
      "volume": 5.538960000000008,
      "bounds": [
        [
          -42.2,
          105.94,
          2.0
        ],
        [
          -33.8,
          121.06,
          2.1
        ]
      ]
    },
    {
      "volume": 5.538960000000001,
      "bounds": [
        [
          -42.2,
          -127.07658975,
          2.0
        ],
        [
          -33.8,
          -111.95658975,
          2.1
        ]
      ]
    },
    {
      "volume": 7.850000000000007,
      "bounds": [
        [
          37.3734375,
          34.96375,
          2.0
        ],
        [
          55.3734375,
          44.96375,
          2.1
        ]
      ]
    },
    {
      "volume": 7.850000000000008,
      "bounds": [
        [
          37.3734375,
          -124.51658975,
          2.0
        ],
        [
          55.3734375,
          -114.51658975,
          2.1
        ]
      ]
    },
    {
      "volume": 321824.0660898556,
      "bounds": [
        [
          -79.85,
          -159.855,
          0.0
        ],
        [
          79.85,
          159.85500000000002,
          17.5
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
      "first": 1,
      "second": 8,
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
      "first": 2,
      "second": 8,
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
      "first": 3,
      "second": 8,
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
      "first": 4,
      "second": 8,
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
      "first": 5,
      "second": 8,
      "volume": 0.0
    },
    {
      "first": 6,
      "second": 7,
      "volume": 0.0
    },
    {
      "first": 6,
      "second": 8,
      "volume": 0.0
    },
    {
      "first": 7,
      "second": 8,
      "volume": 0.0
    }
  ]
}
```

### Native save and reopen

```json
[
  {
    "state": "nominal-reopened",
    "file": "nominal-reopened.sc",
    "bytes": 1561650,
    "measured": {
      "solids": 8,
      "parts": [
        {
          "volume": 321824.0660898555,
          "bounds": [
            [
              -79.85,
              -159.855,
              0.0
            ],
            [
              79.85,
              159.855,
              17.5
            ]
          ]
        },
        {
          "volume": 2768.8607279999997,
          "bounds": [
            [
              -13.95,
              -118.25,
              2.63
            ],
            [
              13.95,
              -108.75,
              13.27
            ]
          ]
        },
        {
          "volume": 2768.8607279999997,
          "bounds": [
            [
              -13.95,
              108.75,
              2.63
            ],
            [
              13.95,
              118.25,
              13.27
            ]
          ]
        },
        {
          "volume": 1820.0000000000005,
          "bounds": [
            [
              20.449375,
              -41.971,
              3.0
            ],
            [
              33.449375,
              -21.970999999999997,
              10.0
            ]
          ]
        },
        {
          "volume": 5.538960000000008,
          "bounds": [
            [
              -42.2,
              105.94,
              2.0
            ],
            [
              -33.8,
              121.06,
              2.1
            ]
          ]
        },
        {
          "volume": 5.538960000000002,
          "bounds": [
            [
              -42.2,
              -127.07658975,
              2.0
            ],
            [
              -33.8,
              -111.95658975,
              2.1
            ]
          ]
        },
        {
          "volume": 7.850000000000006,
          "bounds": [
            [
              37.3734375,
              34.96375,
              2.0
            ],
            [
              55.3734375,
              44.96375,
              2.1
            ]
          ]
        },
        {
          "volume": 7.850000000000006,
          "bounds": [
            [
              37.3734375,
              -124.51658975,
              2.0
            ],
            [
              55.3734375,
              -114.51658975,
              2.1
            ]
          ]
        }
      ],
      "volume": 329208.5654658555,
      "bounds": [
        [
          -79.85,
          -159.855,
          0.0
        ],
        [
          79.85,
          159.855,
          17.5
        ]
      ]
    },
    "step_volume": 329208.56546585565,
    "step_fixed_volume": 329208.56546585576,
    "step_integration_error": 2.306962328954786e-15,
    "step_solids": 8,
    "points": [
      {
        "point": [
          -72,
          -152,
          2.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -70.6,
          -152,
          2.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -70.4,
          -152,
          2.1
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -72,
          -152,
          8
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -70.6,
          -152,
          8
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -70.4,
          -152,
          8
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -72,
          -152,
          14.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -70.6,
          -152,
          14.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -70.4,
          -152,
          14.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -72,
          -152,
          1.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -72,
          -152,
          15.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -68.2,
          -152,
          14.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -67.5,
          -152,
          14.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -67.5,
          -152,
          13.6
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -72,
          0,
          2.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -70.6,
          0,
          2.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -70.4,
          0,
          2.1
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -72,
          0,
          8
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -70.6,
          0,
          8
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -70.4,
          0,
          8
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -72,
          0,
          14.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -70.6,
          0,
          14.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -70.4,
          0,
          14.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -72,
          0,
          1.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -72,
          0,
          15.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -68.2,
          0,
          14.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -67.5,
          0,
          14.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -67.5,
          0,
          13.6
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -72,
          152,
          2.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -70.6,
          152,
          2.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -70.4,
          152,
          2.1
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -72,
          152,
          8
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -70.6,
          152,
          8
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -70.4,
          152,
          8
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -72,
          152,
          14.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -70.6,
          152,
          14.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -70.4,
          152,
          14.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -72,
          152,
          1.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -72,
          152,
          15.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -68.2,
          152,
          14.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -67.5,
          152,
          14.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -67.5,
          152,
          13.6
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          72,
          -152,
          2.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          73.4,
          -152,
          2.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          73.6,
          -152,
          2.1
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          72,
          -152,
          8
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          73.4,
          -152,
          8
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          73.6,
          -152,
          8
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          72,
          -152,
          14.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          73.4,
          -152,
          14.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          73.6,
          -152,
          14.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          72,
          -152,
          1.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          72,
          -152,
          15.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          75.8,
          -152,
          14.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          76.5,
          -152,
          14.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          76.5,
          -152,
          13.6
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          72,
          0,
          2.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          73.4,
          0,
          2.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          73.6,
          0,
          2.1
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          72,
          0,
          8
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          73.4,
          0,
          8
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          73.6,
          0,
          8
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          72,
          0,
          14.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          73.4,
          0,
          14.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          73.6,
          0,
          14.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          72,
          0,
          1.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          72,
          0,
          15.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          75.8,
          0,
          14.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          76.5,
          0,
          14.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          76.5,
          0,
          13.6
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          72,
          152,
          2.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          73.4,
          152,
          2.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          73.6,
          152,
          2.1
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          72,
          152,
          8
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          73.4,
          152,
          8
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          73.6,
          152,
          8
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          72,
          152,
          14.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          73.4,
          152,
          14.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          73.6,
          152,
          14.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          72,
          152,
          1.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          72,
          152,
          15.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          75.8,
          152,
          14.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          76.5,
          152,
          14.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          76.5,
          152,
          13.6
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -72,
          -141,
          2.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -73.15,
          -141,
          2.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -73.35,
          -141,
          2.1
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -72,
          -141,
          11.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -73.15,
          -141,
          11.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -73.35,
          -141,
          11.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -72,
          -141,
          1.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -76.9,
          -141,
          12.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -77.1,
          -141,
          12.1
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -76.9,
          -141,
          11.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          72,
          -141,
          2.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          70.85,
          -141,
          2.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          70.65,
          -141,
          2.1
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          72,
          -141,
          11.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          70.85,
          -141,
          11.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          70.65,
          -141,
          11.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          72,
          -141,
          1.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          67.1,
          -141,
          12.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          66.9,
          -141,
          12.1
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          67.1,
          -141,
          11.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          72,
          11,
          2.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          70.85,
          11,
          2.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          70.65,
          11,
          2.1
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          72,
          11,
          11.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          70.85,
          11,
          11.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          70.65,
          11,
          11.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          72,
          11,
          1.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          67.1,
          11,
          12.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          66.9,
          11,
          12.1
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          67.1,
          11,
          11.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -72,
          -11,
          2.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -73.15,
          -11,
          2.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -73.35,
          -11,
          2.1
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -72,
          -11,
          11.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -73.15,
          -11,
          11.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -73.35,
          -11,
          11.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -72,
          -11,
          1.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -76.9,
          -11,
          12.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -77.1,
          -11,
          12.1
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -76.9,
          -11,
          11.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -72,
          141,
          2.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -73.15,
          141,
          2.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -73.35,
          141,
          2.1
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -72,
          141,
          11.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -73.15,
          141,
          11.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -73.35,
          141,
          11.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -72,
          141,
          1.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -76.9,
          141,
          12.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -77.1,
          141,
          12.1
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -76.9,
          141,
          11.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          72,
          141,
          2.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          70.85,
          141,
          2.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          70.65,
          141,
          2.1
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          72,
          141,
          11.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          70.85,
          141,
          11.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          70.65,
          141,
          11.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          72,
          141,
          1.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          67.1,
          141,
          12.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          66.9,
          141,
          12.1
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          67.1,
          141,
          11.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0,
          -120,
          1.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0,
          -120,
          2.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          60,
          -120,
          13
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          70,
          -120,
          9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0,
          -40,
          1.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0,
          -40,
          2.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          60,
          -40,
          13
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          70,
          -40,
          9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0,
          40,
          1.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0,
          40,
          2.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          60,
          40,
          13
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          70,
          40,
          9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0,
          120,
          1.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0,
          120,
          2.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          60,
          120,
          13
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          70,
          120,
          9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0,
          -80,
          10
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0,
          -71.5,
          10
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          25,
          -71.5,
          10
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0,
          0,
          10
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0,
          8.5,
          10
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          25,
          8.5,
          10
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0,
          80,
          10
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0,
          88.5,
          10
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          25,
          88.5,
          10
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          75,
          110,
          17.4
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          75,
          110,
          17.6
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          76.6,
          110,
          16
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -75,
          -110,
          17.4
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -75,
          -110,
          17.6
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -73.4,
          -110,
          16
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -79.65,
          50,
          1
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -79.95,
          50,
          1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -78.8,
          50,
          14.4
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -78.4,
          50,
          14.4
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0,
          -159.65,
          1
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0,
          -159.95,
          1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          0,
          -158.8,
          14.4
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          0,
          -158.4,
          14.4
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          79.65,
          50,
          1
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          79.95,
          50,
          1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          78.8,
          50,
          14.4
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          78.4,
          50,
          14.4
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0,
          159.65,
          1
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0,
          159.95,
          1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          0,
          158.8,
          14.4
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          0,
          158.4,
          14.4
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0,
          -113.5,
          12.8
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0,
          -113.5,
          13.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          12,
          -113.5,
          13.1
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          14.1,
          -113.5,
          8
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          0,
          113.5,
          12.8
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0,
          113.5,
          13.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          12,
          113.5,
          13.1
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          14.1,
          113.5,
          8
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          26.949375,
          -31.971,
          9.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          26.949375,
          -31.971,
          10.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          33.55,
          -31.971,
          5
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -38,
          113.5,
          2.05
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -38,
          113.5,
          2.15
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -38,
          -119.51658975,
          2.05
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -38,
          -119.51658975,
          2.15
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          46.3734375,
          39.96375,
          2.05
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          46.3734375,
          39.96375,
          2.15
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          46.3734375,
          -119.51658975,
          2.05
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          46.3734375,
          -119.51658975,
          2.15
        ],
        "expected": false,
        "actual": false
      }
    ],
    "cylindrical_walls": [
      {
        "expected": [
          -72,
          -152,
          1.5,
          2,
          15
        ],
        "faces": 1,
        "expected_area_mm2": 122.52211349000193,
        "z_interval_mm": [
          2.0,
          15.0
        ],
        "area_mm2": 122.52211349000096,
        "centers_and_radii": [
          [
            -71.99999999999999,
            -152.0,
            1.4999999999999876
          ]
        ]
      },
      {
        "expected": [
          -72,
          0,
          1.5,
          2,
          15
        ],
        "faces": 1,
        "expected_area_mm2": 122.52211349000193,
        "z_interval_mm": [
          2.0,
          15.0
        ],
        "area_mm2": 122.52211349000103,
        "centers_and_radii": [
          [
            -72.0,
            5.329070518200751e-15,
            1.4999999999999898
          ]
        ]
      },
      {
        "expected": [
          -72,
          152,
          1.5,
          2,
          15
        ],
        "faces": 1,
        "expected_area_mm2": 122.52211349000193,
        "z_interval_mm": [
          2.0,
          15.0
        ],
        "area_mm2": 122.52211349000096,
        "centers_and_radii": [
          [
            -71.99999999999999,
            152.0,
            1.4999999999999876
          ]
        ]
      },
      {
        "expected": [
          72,
          -152,
          1.5,
          2,
          15
        ],
        "faces": 1,
        "expected_area_mm2": 122.52211349000193,
        "z_interval_mm": [
          2.0,
          15.0
        ],
        "area_mm2": 122.52211349000096,
        "centers_and_radii": [
          [
            72.00000000000001,
            -152.0,
            1.4999999999999876
          ]
        ]
      },
      {
        "expected": [
          72,
          0,
          1.5,
          2,
          15
        ],
        "faces": 1,
        "expected_area_mm2": 122.52211349000193,
        "z_interval_mm": [
          2.0,
          15.0
        ],
        "area_mm2": 122.52211349000103,
        "centers_and_radii": [
          [
            72.0,
            5.329070518200751e-15,
            1.4999999999999898
          ]
        ]
      },
      {
        "expected": [
          72,
          152,
          1.5,
          2,
          15
        ],
        "faces": 1,
        "expected_area_mm2": 122.52211349000193,
        "z_interval_mm": [
          2.0,
          15.0
        ],
        "area_mm2": 122.52211349000096,
        "centers_and_radii": [
          [
            72.00000000000001,
            152.0,
            1.4999999999999876
          ]
        ]
      }
    ],
    "wall_errors": [],
    "step_parts": [
      {
        "volume": 2768.860728,
        "bounds": [
          [
            -13.95,
            -118.25,
            2.63
          ],
          [
            13.95,
            -108.75,
            13.27
          ]
        ]
      },
      {
        "volume": 2768.8607280000006,
        "bounds": [
          [
            -13.95,
            108.75,
            2.63
          ],
          [
            13.95,
            118.25,
            13.27
          ]
        ]
      },
      {
        "volume": 1820.0000000000005,
        "bounds": [
          [
            20.449375,
            -41.971,
            3.0
          ],
          [
            33.449375,
            -21.970999999999997,
            10.0
          ]
        ]
      },
      {
        "volume": 5.538960000000008,
        "bounds": [
          [
            -42.2,
            105.94,
            2.0
          ],
          [
            -33.8,
            121.06,
            2.1
          ]
        ]
      },
      {
        "volume": 5.538960000000001,
        "bounds": [
          [
            -42.2,
            -127.07658975,
            2.0
          ],
          [
            -33.8,
            -111.95658975,
            2.1
          ]
        ]
      },
      {
        "volume": 7.850000000000007,
        "bounds": [
          [
            37.3734375,
            34.96375,
            2.0
          ],
          [
            55.3734375,
            44.96375,
            2.1
          ]
        ]
      },
      {
        "volume": 7.850000000000008,
        "bounds": [
          [
            37.3734375,
            -124.51658975,
            2.0
          ],
          [
            55.3734375,
            -114.51658975,
            2.1
          ]
        ]
      },
      {
        "volume": 321824.0660898556,
        "bounds": [
          [
            -79.85,
            -159.855,
            0.0
          ],
          [
            79.85,
            159.85500000000002,
            17.5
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
        "first": 1,
        "second": 8,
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
        "first": 2,
        "second": 8,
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
        "first": 3,
        "second": 8,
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
        "first": 4,
        "second": 8,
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
        "first": 5,
        "second": 8,
        "volume": 0.0
      },
      {
        "first": 6,
        "second": 7,
        "volume": 0.0
      },
      {
        "first": 6,
        "second": 8,
        "volume": 0.0
      },
      {
        "first": 7,
        "second": 8,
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
          "name": "Hub75Panel"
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
        }
      ],
      "parameters": [],
      "features": [
        {
          "id": 3,
          "component": 1,
          "type": "box"
        },
        {
          "id": 4,
          "component": 1,
          "type": "box"
        },
        {
          "id": 5,
          "component": 1,
          "type": "draft"
        },
        {
          "id": 6,
          "component": 1,
          "type": "combine"
        },
        {
          "id": 7,
          "component": 1,
          "type": "sketch"
        },
        {
          "id": 8,
          "component": 1,
          "type": "extrude"
        },
        {
          "id": 9,
          "component": 1,
          "type": "sketch"
        },
        {
          "id": 10,
          "component": 1,
          "type": "hole"
        },
        {
          "id": 11,
          "component": 1,
          "type": "cylinder"
        },
        {
          "id": 12,
          "component": 1,
          "type": "combine"
        },
        {
          "id": 13,
          "component": 1,
          "type": "sketch"
        },
        {
          "id": 14,
          "component": 1,
          "type": "hole"
        },
        {
          "id": 15,
          "component": 1,
          "type": "cylinder"
        },
        {
          "id": 16,
          "component": 1,
          "type": "combine"
        },
        {
          "id": 17,
          "component": 1,
          "type": "sketch"
        },
        {
          "id": 18,
          "component": 1,
          "type": "hole"
        },
        {
          "id": 19,
          "component": 1,
          "type": "cylinder"
        },
        {
          "id": 20,
          "component": 1,
          "type": "combine"
        },
        {
          "id": 21,
          "component": 1,
          "type": "sketch"
        },
        {
          "id": 22,
          "component": 1,
          "type": "hole"
        },
        {
          "id": 23,
          "component": 1,
          "type": "cylinder"
        },
        {
          "id": 24,
          "component": 1,
          "type": "combine"
        },
        {
          "id": 25,
          "component": 1,
          "type": "sketch"
        },
        {
          "id": 26,
          "component": 1,
          "type": "hole"
        },
        {
          "id": 27,
          "component": 1,
          "type": "cylinder"
        },
        {
          "id": 28,
          "component": 1,
          "type": "combine"
        },
        {
          "id": 29,
          "component": 1,
          "type": "sketch"
        },
        {
          "id": 30,
          "component": 1,
          "type": "hole"
        },
        {
          "id": 31,
          "component": 1,
          "type": "cylinder"
        },
        {
          "id": 32,
          "component": 1,
          "type": "cylinder"
        },
        {
          "id": 33,
          "component": 1,
          "type": "combine"
        },
        {
          "id": 34,
          "component": 1,
          "type": "sketch"
        },
        {
          "id": 35,
          "component": 1,
          "type": "hole"
        },
        {
          "id": 36,
          "component": 1,
          "type": "cylinder"
        },
        {
          "id": 37,
          "component": 1,
          "type": "combine"
        },
        {
          "id": 38,
          "component": 1,
          "type": "sketch"
        },
        {
          "id": 39,
          "component": 1,
          "type": "hole"
        },
        {
          "id": 40,
          "component": 1,
          "type": "cylinder"
        },
        {
          "id": 41,
          "component": 1,
          "type": "combine"
        },
        {
          "id": 42,
          "component": 1,
          "type": "sketch"
        },
        {
          "id": 43,
          "component": 1,
          "type": "hole"
        },
        {
          "id": 44,
          "component": 1,
          "type": "cylinder"
        },
        {
          "id": 45,
          "component": 1,
          "type": "combine"
        },
        {
          "id": 46,
          "component": 1,
          "type": "sketch"
        },
        {
          "id": 47,
          "component": 1,
          "type": "hole"
        },
        {
          "id": 48,
          "component": 1,
          "type": "cylinder"
        },
        {
          "id": 49,
          "component": 1,
          "type": "combine"
        },
        {
          "id": 50,
          "component": 1,
          "type": "sketch"
        },
        {
          "id": 51,
          "component": 1,
          "type": "hole"
        },
        {
          "id": 52,
          "component": 1,
          "type": "cylinder"
        },
        {
          "id": 53,
          "component": 1,
          "type": "combine"
        },
        {
          "id": 54,
          "component": 1,
          "type": "sketch"
        },
        {
          "id": 55,
          "component": 1,
          "type": "hole"
        },
        {
          "id": 56,
          "component": 1,
          "type": "cylinder"
        },
        {
          "id": 57,
          "component": 1,
          "type": "cylinder"
        },
        {
          "id": 58,
          "component": 1,
          "type": "combine"
        },
        {
          "id": 59,
          "component": 1,
          "type": "sketch"
        },
        {
          "id": 60,
          "component": 1,
          "type": "hole"
        },
        {
          "id": 61,
          "component": 1,
          "type": "sketch"
        },
        {
          "id": 62,
          "component": 1,
          "type": "hole"
        },
        {
          "id": 63,
          "component": 1,
          "type": "sketch"
        },
        {
          "id": 64,
          "component": 1,
          "type": "hole"
        },
        {
          "id": 65,
          "component": 1,
          "type": "sketch"
        },
        {
          "id": 66,
          "component": 1,
          "type": "hole"
        },
        {
          "id": 67,
          "component": 1,
          "type": "sketch"
        },
        {
          "id": 68,
          "component": 1,
          "type": "hole"
        },
        {
          "id": 69,
          "component": 1,
          "type": "sketch"
        },
        {
          "id": 70,
          "component": 1,
          "type": "hole"
        },
        {
          "id": 71,
          "component": 1,
          "type": "sketch"
        },
        {
          "id": 72,
          "component": 1,
          "type": "extrude"
        },
        {
          "id": 73,
          "component": 1,
          "type": "sketch"
        },
        {
          "id": 74,
          "component": 1,
          "type": "extrude"
        },
        {
          "id": 75,
          "component": 1,
          "type": "box"
        },
        {
          "id": 76,
          "component": 1,
          "type": "box"
        },
        {
          "id": 77,
          "component": 1,
          "type": "box"
        },
        {
          "id": 78,
          "component": 1,
          "type": "box"
        },
        {
          "id": 79,
          "component": 1,
          "type": "box"
        },
        {
          "id": 80,
          "component": 1,
          "type": "sketch"
        },
        {
          "id": 81,
          "component": 1,
          "type": "extrude"
        },
        {
          "id": 82,
          "component": 1,
          "type": "sketch"
        },
        {
          "id": 83,
          "component": 1,
          "type": "extrude"
        },
        {
          "id": 84,
          "component": 1,
          "type": "sketch"
        },
        {
          "id": 85,
          "component": 1,
          "type": "extrude"
        },
        {
          "id": 86,
          "component": 1,
          "type": "sketch"
        },
        {
          "id": 87,
          "component": 1,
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
    "volume": 329208.565465855,
    "bounds": [
      [
        -79.85,
        -159.855,
        0
      ],
      [
        79.85,
        159.855,
        17.5
      ]
    ],
    "solids": 8,
    "error": null,
    "parts": [
      {
        "name": "Housing",
        "volume": 321824.066089855,
        "bounds": [
          [
            -79.85,
            -159.855,
            0
          ],
          [
            79.85,
            159.855,
            17.5
          ]
        ]
      },
      {
        "name": "Data lower",
        "volume": 2768.860728,
        "bounds": [
          [
            -13.95,
            -118.25,
            2.63
          ],
          [
            13.95,
            -108.75,
            13.27
          ]
        ]
      },
      {
        "name": "Data upper",
        "volume": 2768.860728,
        "bounds": [
          [
            -13.95,
            108.75,
            2.63
          ],
          [
            13.95,
            118.25,
            13.27
          ]
        ]
      },
      {
        "name": "Power",
        "volume": 1820,
        "bounds": [
          [
            20.449375,
            -41.971,
            3
          ],
          [
            33.449375,
            -21.971,
            10
          ]
        ]
      },
      {
        "name": "Down upper",
        "volume": 5.53896,
        "bounds": [
          [
            -42.2,
            105.94,
            2
          ],
          [
            -33.8,
            121.06,
            2.1
          ]
        ]
      },
      {
        "name": "Down lower",
        "volume": 5.53896,
        "bounds": [
          [
            -42.2,
            -127.07658975,
            2
          ],
          [
            -33.8,
            -111.95658975,
            2.1
          ]
        ]
      },
      {
        "name": "Right upper",
        "volume": 7.85,
        "bounds": [
          [
            37.3734375,
            34.96375,
            2
          ],
          [
            55.3734375,
            44.96375,
            2.1
          ]
        ]
      },
      {
        "name": "Right lower",
        "volume": 7.85,
        "bounds": [
          [
            37.3734375,
            -124.51658975,
            2
          ],
          [
            55.3734375,
            -114.51658975,
            2.1
          ]
        ]
      }
    ]
  },
  "measured": {
    "solids": 8,
    "parts": [
      {
        "volume": 321824.0660898571,
        "bounds": [
          [
            -79.85,
            -159.855,
            0.0
          ],
          [
            79.85000000000001,
            159.855,
            17.5
          ]
        ]
      },
      {
        "volume": 2768.860728,
        "bounds": [
          [
            -13.95,
            -118.25,
            2.63
          ],
          [
            13.95,
            -108.75,
            13.27
          ]
        ]
      },
      {
        "volume": 2768.860728,
        "bounds": [
          [
            -13.95,
            108.75,
            2.63
          ],
          [
            13.95,
            118.25,
            13.27
          ]
        ]
      },
      {
        "volume": 1820.0000000000007,
        "bounds": [
          [
            20.449375,
            -41.971000000000004,
            3.0
          ],
          [
            33.449375,
            -21.971000000000004,
            10.0
          ]
        ]
      },
      {
        "volume": 5.538960000000006,
        "bounds": [
          [
            -42.2,
            105.94,
            2.0
          ],
          [
            -33.8,
            121.06,
            2.1
          ]
        ]
      },
      {
        "volume": 5.5389599999999986,
        "bounds": [
          [
            -42.2,
            -127.07658975,
            2.0
          ],
          [
            -33.8,
            -111.95658975,
            2.1
          ]
        ]
      },
      {
        "volume": 7.850000000000005,
        "bounds": [
          [
            37.3734375,
            34.96375,
            2.0
          ],
          [
            55.3734375,
            44.96375,
            2.1
          ]
        ]
      },
      {
        "volume": 7.850000000000004,
        "bounds": [
          [
            37.3734375,
            -124.51658975,
            2.0
          ],
          [
            55.3734375,
            -114.51658975,
            2.1
          ]
        ]
      }
    ],
    "volume": 329208.5654658571,
    "bounds": [
      [
        -79.85,
        -159.855,
        0.0
      ],
      [
        79.85000000000001,
        159.855,
        17.5
      ]
    ]
  },
  "step_volume": 329208.56546591816,
  "step_fixed_volume": 329208.5654659053,
  "step_integration_error": 2.6386824023994014e-15,
  "problem": null,
  "assertions": []
}
```

### Individual assembly solids and interference

```json
{
  "expected": [
    {
      "name": "Housing",
      "volume": 321824.066089855,
      "bounds": [
        [
          -79.85,
          -159.855,
          0
        ],
        [
          79.85,
          159.855,
          17.5
        ]
      ]
    },
    {
      "name": "Data lower",
      "volume": 2768.860728,
      "bounds": [
        [
          -13.95,
          -118.25,
          2.63
        ],
        [
          13.95,
          -108.75,
          13.27
        ]
      ]
    },
    {
      "name": "Data upper",
      "volume": 2768.860728,
      "bounds": [
        [
          -13.95,
          108.75,
          2.63
        ],
        [
          13.95,
          118.25,
          13.27
        ]
      ]
    },
    {
      "name": "Power",
      "volume": 1820,
      "bounds": [
        [
          20.449375,
          -41.971,
          3
        ],
        [
          33.449375,
          -21.971,
          10
        ]
      ]
    },
    {
      "name": "Down upper",
      "volume": 5.53896,
      "bounds": [
        [
          -42.2,
          105.94,
          2
        ],
        [
          -33.8,
          121.06,
          2.1
        ]
      ]
    },
    {
      "name": "Down lower",
      "volume": 5.53896,
      "bounds": [
        [
          -42.2,
          -127.07658975,
          2
        ],
        [
          -33.8,
          -111.95658975,
          2.1
        ]
      ]
    },
    {
      "name": "Right upper",
      "volume": 7.85,
      "bounds": [
        [
          37.3734375,
          34.96375,
          2
        ],
        [
          55.3734375,
          44.96375,
          2.1
        ]
      ]
    },
    {
      "name": "Right lower",
      "volume": 7.85,
      "bounds": [
        [
          37.3734375,
          -124.51658975,
          2
        ],
        [
          55.3734375,
          -114.51658975,
          2.1
        ]
      ]
    }
  ],
  "native": [
    {
      "volume": 321824.0660898571,
      "bounds": [
        [
          -79.85,
          -159.855,
          0.0
        ],
        [
          79.85000000000001,
          159.855,
          17.5
        ]
      ]
    },
    {
      "volume": 2768.860728,
      "bounds": [
        [
          -13.95,
          -118.25,
          2.63
        ],
        [
          13.95,
          -108.75,
          13.27
        ]
      ]
    },
    {
      "volume": 2768.860728,
      "bounds": [
        [
          -13.95,
          108.75,
          2.63
        ],
        [
          13.95,
          118.25,
          13.27
        ]
      ]
    },
    {
      "volume": 1820.0000000000007,
      "bounds": [
        [
          20.449375,
          -41.971000000000004,
          3.0
        ],
        [
          33.449375,
          -21.971000000000004,
          10.0
        ]
      ]
    },
    {
      "volume": 5.538960000000006,
      "bounds": [
        [
          -42.2,
          105.94,
          2.0
        ],
        [
          -33.8,
          121.06,
          2.1
        ]
      ]
    },
    {
      "volume": 5.5389599999999986,
      "bounds": [
        [
          -42.2,
          -127.07658975,
          2.0
        ],
        [
          -33.8,
          -111.95658975,
          2.1
        ]
      ]
    },
    {
      "volume": 7.850000000000005,
      "bounds": [
        [
          37.3734375,
          34.96375,
          2.0
        ],
        [
          55.3734375,
          44.96375,
          2.1
        ]
      ]
    },
    {
      "volume": 7.850000000000004,
      "bounds": [
        [
          37.3734375,
          -124.51658975,
          2.0
        ],
        [
          55.3734375,
          -114.51658975,
          2.1
        ]
      ]
    }
  ],
  "step": [
    {
      "volume": 321824.06608991825,
      "bounds": [
        [
          -79.85,
          -159.855,
          0.0
        ],
        [
          79.85000000000011,
          159.855,
          17.5
        ]
      ]
    },
    {
      "volume": 2768.860728,
      "bounds": [
        [
          -13.95,
          -118.25,
          2.63
        ],
        [
          13.95,
          -108.75,
          13.27
        ]
      ]
    },
    {
      "volume": 2768.860728,
      "bounds": [
        [
          -13.95,
          108.75,
          2.63
        ],
        [
          13.95,
          118.25,
          13.27
        ]
      ]
    },
    {
      "volume": 1820.0000000000005,
      "bounds": [
        [
          20.449375,
          -41.971,
          3.0
        ],
        [
          33.449375,
          -21.971,
          10.0
        ]
      ]
    },
    {
      "volume": 5.53896000000001,
      "bounds": [
        [
          -42.2,
          105.94,
          2.0
        ],
        [
          -33.8,
          121.06,
          2.1
        ]
      ]
    },
    {
      "volume": 5.538960000000001,
      "bounds": [
        [
          -42.2,
          -127.07658975,
          2.0
        ],
        [
          -33.8,
          -111.95658975,
          2.1
        ]
      ]
    },
    {
      "volume": 7.8500000000000085,
      "bounds": [
        [
          37.3734375,
          34.96375,
          2.0
        ],
        [
          55.3734375,
          44.96375,
          2.1
        ]
      ]
    },
    {
      "volume": 7.8500000000000085,
      "bounds": [
        [
          37.3734375,
          -124.51658975,
          2.0
        ],
        [
          55.3734375,
          -114.51658975,
          2.1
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
      "first": 1,
      "second": 8,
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
      "first": 2,
      "second": 8,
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
      "first": 3,
      "second": 8,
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
      "first": 4,
      "second": 8,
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
      "first": 5,
      "second": 8,
      "volume": 0.0
    },
    {
      "first": 6,
      "second": 7,
      "volume": 0.0
    },
    {
      "first": 6,
      "second": 8,
      "volume": 0.0
    },
    {
      "first": 7,
      "second": 8,
      "volume": 0.0
    }
  ]
}
```

### Native save and reopen

```json
[
  {
    "state": "nominal-reopened",
    "file": "nominal-reopened.mitcad",
    "bytes": 100097,
    "measured": {
      "solids": 8,
      "parts": [
        {
          "volume": 321824.0660898571,
          "bounds": [
            [
              -79.85,
              -159.855,
              0.0
            ],
            [
              79.85000000000001,
              159.855,
              17.5
            ]
          ]
        },
        {
          "volume": 2768.860728,
          "bounds": [
            [
              -13.95,
              -118.25,
              2.63
            ],
            [
              13.95,
              -108.75,
              13.27
            ]
          ]
        },
        {
          "volume": 2768.860728,
          "bounds": [
            [
              -13.95,
              108.75,
              2.63
            ],
            [
              13.95,
              118.25,
              13.27
            ]
          ]
        },
        {
          "volume": 1820.0000000000007,
          "bounds": [
            [
              20.449375,
              -41.971000000000004,
              3.0
            ],
            [
              33.449375,
              -21.971000000000004,
              10.0
            ]
          ]
        },
        {
          "volume": 5.538960000000006,
          "bounds": [
            [
              -42.2,
              105.94,
              2.0
            ],
            [
              -33.8,
              121.06,
              2.1
            ]
          ]
        },
        {
          "volume": 5.5389599999999986,
          "bounds": [
            [
              -42.2,
              -127.07658975,
              2.0
            ],
            [
              -33.8,
              -111.95658975,
              2.1
            ]
          ]
        },
        {
          "volume": 7.850000000000005,
          "bounds": [
            [
              37.3734375,
              34.96375,
              2.0
            ],
            [
              55.3734375,
              44.96375,
              2.1
            ]
          ]
        },
        {
          "volume": 7.850000000000004,
          "bounds": [
            [
              37.3734375,
              -124.51658975,
              2.0
            ],
            [
              55.3734375,
              -114.51658975,
              2.1
            ]
          ]
        }
      ],
      "volume": 329208.5654658571,
      "bounds": [
        [
          -79.85,
          -159.855,
          0.0
        ],
        [
          79.85000000000001,
          159.855,
          17.5
        ]
      ]
    },
    "step_volume": 329208.56546591816,
    "step_fixed_volume": 329208.5654659053,
    "step_integration_error": 2.6386824023994014e-15,
    "step_solids": 8,
    "points": [
      {
        "point": [
          -72,
          -152,
          2.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -70.6,
          -152,
          2.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -70.4,
          -152,
          2.1
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -72,
          -152,
          8
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -70.6,
          -152,
          8
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -70.4,
          -152,
          8
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -72,
          -152,
          14.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -70.6,
          -152,
          14.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -70.4,
          -152,
          14.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -72,
          -152,
          1.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -72,
          -152,
          15.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -68.2,
          -152,
          14.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -67.5,
          -152,
          14.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -67.5,
          -152,
          13.6
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -72,
          0,
          2.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -70.6,
          0,
          2.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -70.4,
          0,
          2.1
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -72,
          0,
          8
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -70.6,
          0,
          8
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -70.4,
          0,
          8
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -72,
          0,
          14.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -70.6,
          0,
          14.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -70.4,
          0,
          14.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -72,
          0,
          1.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -72,
          0,
          15.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -68.2,
          0,
          14.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -67.5,
          0,
          14.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -67.5,
          0,
          13.6
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -72,
          152,
          2.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -70.6,
          152,
          2.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -70.4,
          152,
          2.1
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -72,
          152,
          8
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -70.6,
          152,
          8
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -70.4,
          152,
          8
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -72,
          152,
          14.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -70.6,
          152,
          14.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -70.4,
          152,
          14.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -72,
          152,
          1.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -72,
          152,
          15.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -68.2,
          152,
          14.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -67.5,
          152,
          14.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -67.5,
          152,
          13.6
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          72,
          -152,
          2.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          73.4,
          -152,
          2.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          73.6,
          -152,
          2.1
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          72,
          -152,
          8
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          73.4,
          -152,
          8
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          73.6,
          -152,
          8
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          72,
          -152,
          14.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          73.4,
          -152,
          14.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          73.6,
          -152,
          14.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          72,
          -152,
          1.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          72,
          -152,
          15.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          75.8,
          -152,
          14.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          76.5,
          -152,
          14.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          76.5,
          -152,
          13.6
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          72,
          0,
          2.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          73.4,
          0,
          2.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          73.6,
          0,
          2.1
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          72,
          0,
          8
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          73.4,
          0,
          8
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          73.6,
          0,
          8
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          72,
          0,
          14.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          73.4,
          0,
          14.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          73.6,
          0,
          14.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          72,
          0,
          1.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          72,
          0,
          15.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          75.8,
          0,
          14.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          76.5,
          0,
          14.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          76.5,
          0,
          13.6
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          72,
          152,
          2.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          73.4,
          152,
          2.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          73.6,
          152,
          2.1
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          72,
          152,
          8
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          73.4,
          152,
          8
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          73.6,
          152,
          8
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          72,
          152,
          14.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          73.4,
          152,
          14.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          73.6,
          152,
          14.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          72,
          152,
          1.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          72,
          152,
          15.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          75.8,
          152,
          14.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          76.5,
          152,
          14.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          76.5,
          152,
          13.6
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -72,
          -141,
          2.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -73.15,
          -141,
          2.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -73.35,
          -141,
          2.1
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -72,
          -141,
          11.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -73.15,
          -141,
          11.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -73.35,
          -141,
          11.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -72,
          -141,
          1.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -76.9,
          -141,
          12.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -77.1,
          -141,
          12.1
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -76.9,
          -141,
          11.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          72,
          -141,
          2.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          70.85,
          -141,
          2.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          70.65,
          -141,
          2.1
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          72,
          -141,
          11.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          70.85,
          -141,
          11.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          70.65,
          -141,
          11.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          72,
          -141,
          1.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          67.1,
          -141,
          12.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          66.9,
          -141,
          12.1
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          67.1,
          -141,
          11.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          72,
          11,
          2.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          70.85,
          11,
          2.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          70.65,
          11,
          2.1
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          72,
          11,
          11.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          70.85,
          11,
          11.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          70.65,
          11,
          11.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          72,
          11,
          1.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          67.1,
          11,
          12.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          66.9,
          11,
          12.1
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          67.1,
          11,
          11.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -72,
          -11,
          2.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -73.15,
          -11,
          2.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -73.35,
          -11,
          2.1
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -72,
          -11,
          11.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -73.15,
          -11,
          11.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -73.35,
          -11,
          11.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -72,
          -11,
          1.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -76.9,
          -11,
          12.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -77.1,
          -11,
          12.1
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -76.9,
          -11,
          11.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -72,
          141,
          2.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -73.15,
          141,
          2.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -73.35,
          141,
          2.1
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -72,
          141,
          11.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -73.15,
          141,
          11.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -73.35,
          141,
          11.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -72,
          141,
          1.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -76.9,
          141,
          12.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -77.1,
          141,
          12.1
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -76.9,
          141,
          11.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          72,
          141,
          2.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          70.85,
          141,
          2.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          70.65,
          141,
          2.1
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          72,
          141,
          11.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          70.85,
          141,
          11.9
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          70.65,
          141,
          11.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          72,
          141,
          1.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          67.1,
          141,
          12.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          66.9,
          141,
          12.1
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          67.1,
          141,
          11.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0,
          -120,
          1.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0,
          -120,
          2.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          60,
          -120,
          13
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          70,
          -120,
          9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0,
          -40,
          1.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0,
          -40,
          2.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          60,
          -40,
          13
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          70,
          -40,
          9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0,
          40,
          1.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0,
          40,
          2.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          60,
          40,
          13
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          70,
          40,
          9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0,
          120,
          1.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0,
          120,
          2.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          60,
          120,
          13
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          70,
          120,
          9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0,
          -80,
          10
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0,
          -71.5,
          10
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          25,
          -71.5,
          10
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0,
          0,
          10
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0,
          8.5,
          10
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          25,
          8.5,
          10
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0,
          80,
          10
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0,
          88.5,
          10
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          25,
          88.5,
          10
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          75,
          110,
          17.4
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          75,
          110,
          17.6
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          76.6,
          110,
          16
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -75,
          -110,
          17.4
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -75,
          -110,
          17.6
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -73.4,
          -110,
          16
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -79.65,
          50,
          1
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -79.95,
          50,
          1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -78.8,
          50,
          14.4
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -78.4,
          50,
          14.4
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0,
          -159.65,
          1
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0,
          -159.95,
          1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          0,
          -158.8,
          14.4
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          0,
          -158.4,
          14.4
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          79.65,
          50,
          1
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          79.95,
          50,
          1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          78.8,
          50,
          14.4
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          78.4,
          50,
          14.4
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0,
          159.65,
          1
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0,
          159.95,
          1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          0,
          158.8,
          14.4
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          0,
          158.4,
          14.4
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0,
          -113.5,
          12.8
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0,
          -113.5,
          13.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          12,
          -113.5,
          13.1
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          14.1,
          -113.5,
          8
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          0,
          113.5,
          12.8
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          0,
          113.5,
          13.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          12,
          113.5,
          13.1
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          14.1,
          113.5,
          8
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          26.949375,
          -31.971,
          9.9
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          26.949375,
          -31.971,
          10.1
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          33.55,
          -31.971,
          5
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -38,
          113.5,
          2.05
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -38,
          113.5,
          2.15
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          -38,
          -119.51658975,
          2.05
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          -38,
          -119.51658975,
          2.15
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          46.3734375,
          39.96375,
          2.05
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          46.3734375,
          39.96375,
          2.15
        ],
        "expected": false,
        "actual": false
      },
      {
        "point": [
          46.3734375,
          -119.51658975,
          2.05
        ],
        "expected": true,
        "actual": true
      },
      {
        "point": [
          46.3734375,
          -119.51658975,
          2.15
        ],
        "expected": false,
        "actual": false
      }
    ],
    "cylindrical_walls": [
      {
        "expected": [
          -72,
          -152,
          1.5,
          2,
          15
        ],
        "faces": 1,
        "expected_area_mm2": 122.52211349000193,
        "z_interval_mm": [
          2.0,
          15.0
        ],
        "area_mm2": 122.52211349000193,
        "centers_and_radii": [
          [
            -72.0,
            -152.0,
            1.5
          ]
        ]
      },
      {
        "expected": [
          -72,
          0,
          1.5,
          2,
          15
        ],
        "faces": 1,
        "expected_area_mm2": 122.52211349000193,
        "z_interval_mm": [
          2.0,
          15.0
        ],
        "area_mm2": 122.52211349000193,
        "centers_and_radii": [
          [
            -72.0,
            0.0,
            1.5
          ]
        ]
      },
      {
        "expected": [
          -72,
          152,
          1.5,
          2,
          15
        ],
        "faces": 1,
        "expected_area_mm2": 122.52211349000193,
        "z_interval_mm": [
          2.0,
          15.0
        ],
        "area_mm2": 122.52211349000193,
        "centers_and_radii": [
          [
            -72.0,
            152.0,
            1.5
          ]
        ]
      },
      {
        "expected": [
          72,
          -152,
          1.5,
          2,
          15
        ],
        "faces": 1,
        "expected_area_mm2": 122.52211349000193,
        "z_interval_mm": [
          2.0,
          15.0
        ],
        "area_mm2": 122.52211349000193,
        "centers_and_radii": [
          [
            72.0,
            -152.0,
            1.5
          ]
        ]
      },
      {
        "expected": [
          72,
          0,
          1.5,
          2,
          15
        ],
        "faces": 1,
        "expected_area_mm2": 122.52211349000193,
        "z_interval_mm": [
          2.0,
          15.0
        ],
        "area_mm2": 122.52211349000193,
        "centers_and_radii": [
          [
            72.0,
            0.0,
            1.5
          ]
        ]
      },
      {
        "expected": [
          72,
          152,
          1.5,
          2,
          15
        ],
        "faces": 1,
        "expected_area_mm2": 122.52211349000193,
        "z_interval_mm": [
          2.0,
          15.0
        ],
        "area_mm2": 122.52211349000193,
        "centers_and_radii": [
          [
            72.0,
            152.0,
            1.5
          ]
        ]
      }
    ],
    "wall_errors": [],
    "step_parts": [
      {
        "volume": 321824.06608991825,
        "bounds": [
          [
            -79.85,
            -159.855,
            0.0
          ],
          [
            79.85000000000011,
            159.855,
            17.5
          ]
        ]
      },
      {
        "volume": 2768.860728,
        "bounds": [
          [
            -13.95,
            -118.25,
            2.63
          ],
          [
            13.95,
            -108.75,
            13.27
          ]
        ]
      },
      {
        "volume": 2768.860728,
        "bounds": [
          [
            -13.95,
            108.75,
            2.63
          ],
          [
            13.95,
            118.25,
            13.27
          ]
        ]
      },
      {
        "volume": 1820.0000000000005,
        "bounds": [
          [
            20.449375,
            -41.971,
            3.0
          ],
          [
            33.449375,
            -21.971,
            10.0
          ]
        ]
      },
      {
        "volume": 5.53896000000001,
        "bounds": [
          [
            -42.2,
            105.94,
            2.0
          ],
          [
            -33.8,
            121.06,
            2.1
          ]
        ]
      },
      {
        "volume": 5.538960000000001,
        "bounds": [
          [
            -42.2,
            -127.07658975,
            2.0
          ],
          [
            -33.8,
            -111.95658975,
            2.1
          ]
        ]
      },
      {
        "volume": 7.8500000000000085,
        "bounds": [
          [
            37.3734375,
            34.96375,
            2.0
          ],
          [
            55.3734375,
            44.96375,
            2.1
          ]
        ]
      },
      {
        "volume": 7.8500000000000085,
        "bounds": [
          [
            37.3734375,
            -124.51658975,
            2.0
          ],
          [
            55.3734375,
            -114.51658975,
            2.1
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
        "first": 1,
        "second": 8,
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
        "first": 2,
        "second": 8,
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
        "first": 3,
        "second": 8,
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
        "first": 4,
        "second": 8,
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
        "first": 5,
        "second": 8,
        "volume": 0.0
      },
      {
        "first": 6,
        "second": 7,
        "volume": 0.0
      },
      {
        "first": 6,
        "second": 8,
        "volume": 0.0
      },
      {
        "first": 7,
        "second": 8,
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
          "name": "Hub75Panel"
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
        }
      ],
      "parameters": [],
      "features": [
        {
          "id": "F1",
          "component": "C2",
          "type": "box"
        },
        {
          "id": "F2",
          "component": "C2",
          "type": "box"
        },
        {
          "id": "F3",
          "component": "C2",
          "type": "draft"
        },
        {
          "id": "F4",
          "component": "C2",
          "type": "combine"
        },
        {
          "id": "F5",
          "component": "C2",
          "type": "sketch"
        },
        {
          "id": "F6",
          "component": "C2",
          "type": "extrude"
        },
        {
          "id": "F7",
          "component": "C2",
          "type": "sketch"
        },
        {
          "id": "F8",
          "component": "C2",
          "type": "hole"
        },
        {
          "id": "F9",
          "component": "C2",
          "type": "cylinder"
        },
        {
          "id": "F10",
          "component": "C2",
          "type": "combine"
        },
        {
          "id": "F11",
          "component": "C2",
          "type": "sketch"
        },
        {
          "id": "F12",
          "component": "C2",
          "type": "hole"
        },
        {
          "id": "F13",
          "component": "C2",
          "type": "cylinder"
        },
        {
          "id": "F14",
          "component": "C2",
          "type": "combine"
        },
        {
          "id": "F15",
          "component": "C2",
          "type": "sketch"
        },
        {
          "id": "F16",
          "component": "C2",
          "type": "hole"
        },
        {
          "id": "F17",
          "component": "C2",
          "type": "cylinder"
        },
        {
          "id": "F18",
          "component": "C2",
          "type": "combine"
        },
        {
          "id": "F19",
          "component": "C2",
          "type": "sketch"
        },
        {
          "id": "F20",
          "component": "C2",
          "type": "hole"
        },
        {
          "id": "F21",
          "component": "C2",
          "type": "cylinder"
        },
        {
          "id": "F22",
          "component": "C2",
          "type": "combine"
        },
        {
          "id": "F23",
          "component": "C2",
          "type": "sketch"
        },
        {
          "id": "F24",
          "component": "C2",
          "type": "hole"
        },
        {
          "id": "F25",
          "component": "C2",
          "type": "cylinder"
        },
        {
          "id": "F26",
          "component": "C2",
          "type": "combine"
        },
        {
          "id": "F27",
          "component": "C2",
          "type": "sketch"
        },
        {
          "id": "F28",
          "component": "C2",
          "type": "hole"
        },
        {
          "id": "F29",
          "component": "C2",
          "type": "cylinder"
        },
        {
          "id": "F30",
          "component": "C2",
          "type": "cylinder"
        },
        {
          "id": "F31",
          "component": "C2",
          "type": "combine"
        },
        {
          "id": "F32",
          "component": "C2",
          "type": "sketch"
        },
        {
          "id": "F33",
          "component": "C2",
          "type": "hole"
        },
        {
          "id": "F34",
          "component": "C2",
          "type": "cylinder"
        },
        {
          "id": "F35",
          "component": "C2",
          "type": "combine"
        },
        {
          "id": "F36",
          "component": "C2",
          "type": "sketch"
        },
        {
          "id": "F37",
          "component": "C2",
          "type": "hole"
        },
        {
          "id": "F38",
          "component": "C2",
          "type": "cylinder"
        },
        {
          "id": "F39",
          "component": "C2",
          "type": "combine"
        },
        {
          "id": "F40",
          "component": "C2",
          "type": "sketch"
        },
        {
          "id": "F41",
          "component": "C2",
          "type": "hole"
        },
        {
          "id": "F42",
          "component": "C2",
          "type": "cylinder"
        },
        {
          "id": "F43",
          "component": "C2",
          "type": "combine"
        },
        {
          "id": "F44",
          "component": "C2",
          "type": "sketch"
        },
        {
          "id": "F45",
          "component": "C2",
          "type": "hole"
        },
        {
          "id": "F46",
          "component": "C2",
          "type": "cylinder"
        },
        {
          "id": "F47",
          "component": "C2",
          "type": "combine"
        },
        {
          "id": "F48",
          "component": "C2",
          "type": "sketch"
        },
        {
          "id": "F49",
          "component": "C2",
          "type": "hole"
        },
        {
          "id": "F50",
          "component": "C2",
          "type": "cylinder"
        },
        {
          "id": "F51",
          "component": "C2",
          "type": "combine"
        },
        {
          "id": "F52",
          "component": "C2",
          "type": "sketch"
        },
        {
          "id": "F53",
          "component": "C2",
          "type": "hole"
        },
        {
          "id": "F54",
          "component": "C2",
          "type": "cylinder"
        },
        {
          "id": "F55",
          "component": "C2",
          "type": "cylinder"
        },
        {
          "id": "F56",
          "component": "C2",
          "type": "combine"
        },
        {
          "id": "F57",
          "component": "C2",
          "type": "sketch"
        },
        {
          "id": "F58",
          "component": "C2",
          "type": "hole"
        },
        {
          "id": "F59",
          "component": "C2",
          "type": "sketch"
        },
        {
          "id": "F60",
          "component": "C2",
          "type": "hole"
        },
        {
          "id": "F61",
          "component": "C2",
          "type": "sketch"
        },
        {
          "id": "F62",
          "component": "C2",
          "type": "hole"
        },
        {
          "id": "F63",
          "component": "C2",
          "type": "sketch"
        },
        {
          "id": "F64",
          "component": "C2",
          "type": "hole"
        },
        {
          "id": "F65",
          "component": "C2",
          "type": "sketch"
        },
        {
          "id": "F66",
          "component": "C2",
          "type": "hole"
        },
        {
          "id": "F67",
          "component": "C2",
          "type": "sketch"
        },
        {
          "id": "F68",
          "component": "C2",
          "type": "hole"
        },
        {
          "id": "F69",
          "component": "C2",
          "type": "sketch"
        },
        {
          "id": "F70",
          "component": "C2",
          "type": "extrude"
        },
        {
          "id": "F71",
          "component": "C2",
          "type": "sketch"
        },
        {
          "id": "F72",
          "component": "C2",
          "type": "extrude"
        },
        {
          "id": "F73",
          "component": "C2",
          "type": "box"
        },
        {
          "id": "F74",
          "component": "C2",
          "type": "box"
        },
        {
          "id": "F75",
          "component": "C2",
          "type": "box"
        },
        {
          "id": "F76",
          "component": "C2",
          "type": "box"
        },
        {
          "id": "F77",
          "component": "C2",
          "type": "box"
        },
        {
          "id": "F78",
          "component": "C2",
          "type": "sketch"
        },
        {
          "id": "F79",
          "component": "C2",
          "type": "extrude"
        },
        {
          "id": "F80",
          "component": "C2",
          "type": "sketch"
        },
        {
          "id": "F81",
          "component": "C2",
          "type": "extrude"
        },
        {
          "id": "F82",
          "component": "C2",
          "type": "sketch"
        },
        {
          "id": "F83",
          "component": "C2",
          "type": "extrude"
        },
        {
          "id": "F84",
          "component": "C2",
          "type": "sketch"
        },
        {
          "id": "F85",
          "component": "C2",
          "type": "extrude"
        }
      ]
    }
  }
]
```
