# top-jaw-loft-pattern

Original top guide using direct lofts and editable native feature patterns.

Source: https://github.com/brainboxemb/catalog.cad.cbpf/tree/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/components/acrylic_letter_clamp

```python
"""Alternative top guide: direct loft features with editable native patterns."""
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
    y = -20
    with Sketch(Plane.YZ.offset(33.2)) as outer:
        outline([(y-foot,10.2),(y+foot,10.2),(y+neck,shoulder),
                 (y+neck,13.5),(y-neck,13.5),(y-neck,shoulder)])
    d = 9.2*dovetail_draft_ratio
    inner_neck = neck+d
    inner_shoulder = shoulder+2*d*(1.25**0.5-1)
    inner_foot = foot+d*1.25**0.5
    with Sketch(Plane.YZ.offset(24)) as inner:
        outline([(y-inner_foot,10.2),(y+inner_foot,10.2),
                 (y+inner_neck,inner_shoulder),(y+inner_neck,13.5),
                 (y-inner_neck,13.5),(y-inner_neck,inner_shoulder)])
    key = outer.loft(inner)
    arm = (arm + key).pattern(key, Linear(dovetail_count,y=40/(dovetail_count-1)))
    with Sketch(Plane.XY.offset(13)) as trim:
        Rectangle(30.2,54).at(x=15.1)
    return arm - trim.extrude(3)

model = build_jaw()
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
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
    ],
    "solids": 1,
    "error": null,
    "parts": []
  },
  "measured": {
    "solids": 1,
    "parts": [
      {
        "volume": 1638.5942977706832,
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
      }
    ],
    "volume": 1638.5942977706832,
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
  "step_volume": 1638.5942977710047,
  "step_fixed_volume": 1638.5942979901977,
  "step_integration_error": 7.57045527529389e-12,
  "problem": null,
  "assertions": []
}
```

### Actual native feature pattern targets

```json
{
  "expected": [
    null
  ],
  "patterns": [
    {
      "command": "solid.pattern.rectangular",
      "features": [
        "Join 1"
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
| As built | 1638.5942977706832 / 1638.594 | PASS |
| dovetail_count = 2 · [picture](solidcraft/edit-01.png) | 1451.6636665146566 / 1451.664 | PASS |
| dovetail_count = 3 · [picture](solidcraft/edit-02.png) | 1638.5942977706832 / 1638.594 | PASS |
| dovetail_draft_ratio = 0.11 · [picture](solidcraft/edit-03.png) | 1646.3655768422796 / 1646.366 | PASS |
| dovetail_draft_ratio = 0.1 · [picture](solidcraft/edit-04.png) | 1638.5942977706832 / 1638.594 | PASS |
| dovetail_edge_land_mm = 0.6 mm · [picture](solidcraft/edit-05.png) | 1637.7013803584105 / 1637.701 | PASS |
| dovetail_edge_land_mm = 0.5 mm · [picture](solidcraft/edit-06.png) | 1638.5942977706832 / 1638.594 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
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
    ],
    "solids": 1,
    "error": null,
    "parts": []
  },
  "measured": {
    "solids": 1,
    "parts": [
      {
        "volume": 1638.5942976250938,
        "bounds": [
          [
            23.9999999,
            -27.0,
            10.1999999
          ],
          [
            33.200000100000004,
            27.0,
            18.2
          ]
        ]
      }
    ],
    "volume": 1638.5942976250938,
    "bounds": [
      [
        23.9999999,
        -27.0,
        10.1999999
      ],
      [
        33.200000100000004,
        27.0,
        18.2
      ]
    ]
  },
  "step_volume": 1638.5942976251142,
  "step_fixed_volume": 1638.594297658849,
  "step_integration_error": 5.04561301200013e-16,
  "problem": null,
  "assertions": []
}
```

### Actual native feature pattern targets

```json
{
  "expected": [
    null
  ],
  "patterns": [
    {
      "command": "rectangular_pattern",
      "features": [
        "F6"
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
| As built | 1638.5942976250938 / 1638.594 | PASS |
| dovetail_count = 2 · [picture](mitcad/edit-01.png) | 1451.6636664178943 / 1451.664 | PASS |
| dovetail_count = 3 · [picture](mitcad/edit-02.png) | 1638.5942976250938 / 1638.594 | PASS |
| dovetail_draft_ratio = 0.11 · [picture](mitcad/edit-03.png) | 1646.3655768976432 / 1646.366 | PASS |
| dovetail_draft_ratio = 0.1 · [picture](mitcad/edit-04.png) | 1638.5942976250938 / 1638.594 | PASS |
| dovetail_edge_land_mm = 0.6 mm · [picture](mitcad/edit-05.png) | 1637.7013803579616 / 1637.701 | PASS |
| dovetail_edge_land_mm = 0.5 mm · [picture](mitcad/edit-06.png) | 1638.5942976250938 / 1638.594 | PASS |

All local probe coordinates and expected values are in result.json.
