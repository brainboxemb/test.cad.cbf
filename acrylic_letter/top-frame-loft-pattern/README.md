# top-frame-loft-pattern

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

    # Each loft is one direct cut. Repeat the two cut features instead of
    # repeating a separate body modified by a draft.
    layout = Linear(dovetail_count, y=40/(dovetail_count-1))
    y = -20
    for sign in (-1,1):
        with Sketch(Plane.YZ.offset(sign*34.2)) as outer:
            outline([(y-4.15,9.9),(y+4.15,9.9),(y+2.1,14),(y-2.1,14)])
        delta = 12.2*dovetail_draft_ratio*1.25**0.5
        with Sketch(Plane.YZ.offset(sign*22)) as inner:
            outline([(y-4.15-delta,9.9),(y+4.15+delta,9.9),
                     (y+2.1+delta,14),(y-2.1-delta,14)])
        socket = outer.loft(inner)
        body = (body - socket).pattern(socket, layout)

    # The top relief is a separate cut with a vertical land.
    a = 2.1 + (1 + dovetail_edge_land_mm)*0.5
    b = a + 12.2*dovetail_draft_ratio*1.25**0.5
    right = [(34.2,-20-a),(34.2,-20+a),(22,-20+b),(22,-20-b)]
    with Sketch(Plane.XY.offset(13-dovetail_edge_land_mm)) as profile:
        outline(right)
        outline([(-x,y) for x,y in reversed(right)])
    relief = profile.extrude(1+dovetail_edge_land_mm)
    return (body - relief).pattern(relief, layout)

model = build_frame()
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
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
    ],
    "solids": 1,
    "error": null,
    "parts": []
  },
  "measured": {
    "solids": 1,
    "parts": [
      {
        "volume": 5930.500476270934,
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
      }
    ],
    "volume": 5930.500476270934,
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
  "step_volume": 5930.500476275084,
  "step_fixed_volume": 5930.50047647044,
  "step_integration_error": 4.741493262813454e-12,
  "problem": null,
  "assertions": []
}
```

### Actual native feature pattern targets

```json
{
  "expected": [
    null,
    null,
    null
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
    },
    {
      "command": "solid.pattern.rectangular",
      "features": [
        "Cut 3"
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
| As built | 5930.500476270934 / 5930.500 | PASS |
| dovetail_count = 2 · [picture](solidcraft/edit-01.png) | 6377.086420690497 / 6377.086 | PASS |
| dovetail_count = 3 · [picture](solidcraft/edit-02.png) | 5930.500476270934 / 5930.500 | PASS |
| dovetail_draft_ratio = 0.11 · [picture](solidcraft/edit-03.png) | 5909.660464811496 / 5909.660 | PASS |
| dovetail_draft_ratio = 0.1 · [picture](solidcraft/edit-04.png) | 5930.500476270934 / 5930.500 | PASS |
| dovetail_edge_land_mm = 0.6 mm · [picture](solidcraft/edit-05.png) | 5927.469626715015 / 5927.470 | PASS |
| dovetail_edge_land_mm = 0.5 mm · [picture](solidcraft/edit-06.png) | 5930.500476270934 / 5930.500 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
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
    ],
    "solids": 1,
    "error": null,
    "parts": []
  },
  "measured": {
    "solids": 1,
    "parts": [
      {
        "volume": 5930.500476290074,
        "bounds": [
          [
            -33.200000100000004,
            -28.0,
            -3.2
          ],
          [
            33.200000100000004,
            28.0,
            13.0000001
          ]
        ]
      }
    ],
    "volume": 5930.500476290074,
    "bounds": [
      [
        -33.200000100000004,
        -28.0,
        -3.2
      ],
      [
        33.200000100000004,
        28.0,
        13.0000001
      ]
    ]
  },
  "step_volume": 5930.50047629011,
  "step_fixed_volume": 5930.500476290061,
  "step_integration_error": 7.108384579681058e-16,
  "problem": null,
  "assertions": []
}
```

### Actual native feature pattern targets

```json
{
  "expected": [
    null,
    null,
    null
  ],
  "patterns": [
    {
      "command": "rectangular_pattern",
      "features": [
        "F10"
      ],
      "bodies": []
    },
    {
      "command": "rectangular_pattern",
      "features": [
        "F14"
      ],
      "bodies": []
    },
    {
      "command": "rectangular_pattern",
      "features": [
        "F18"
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
| As built | 5930.500476290074 / 5930.500 | PASS |
| dovetail_count = 2 · [picture](mitcad/edit-01.png) | 6377.086420703055 / 6377.086 | PASS |
| dovetail_count = 3 · [picture](mitcad/edit-02.png) | 5930.500476290074 / 5930.500 | PASS |
| dovetail_draft_ratio = 0.11 · [picture](mitcad/edit-03.png) | 5909.66046483273 / 5909.660 | PASS |
| dovetail_draft_ratio = 0.1 · [picture](mitcad/edit-04.png) | 5930.500476290074 / 5930.500 | PASS |
| dovetail_edge_land_mm = 0.6 mm · [picture](mitcad/edit-05.png) | 5927.469626734159 / 5927.470 | PASS |
| dovetail_edge_land_mm = 0.5 mm · [picture](mitcad/edit-06.png) | 5930.500476290074 / 5930.500 | PASS |

All local probe coordinates and expected values are in result.json.
