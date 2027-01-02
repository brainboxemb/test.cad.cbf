# top-frame

Original top dovetail with native draft and count-dependent features.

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
      }
    ],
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
  "step_volume": 5930.500476274047,
  "step_fixed_volume": 5930.500476469411,
  "step_integration_error": 4.741493262813466e-12,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 5930.50047627031 / 5930.500 | PASS |
| dovetail_count = 2 · [picture](solidcraft/edit-01.png) | 6377.086420690084 / 6377.086 | PASS |
| dovetail_count = 3 · [picture](solidcraft/edit-02.png) | 5930.50047627031 / 5930.500 | PASS |
| dovetail_draft_ratio = 0.11 · [picture](solidcraft/edit-03.png) | 5909.660464810811 / 5909.660 | PASS |
| dovetail_draft_ratio = 0.1 · [picture](solidcraft/edit-04.png) | 5930.50047627031 / 5930.500 | PASS |
| dovetail_edge_land_mm = 0.6 mm · [picture](solidcraft/edit-05.png) | 5927.469626714417 / 5927.470 | PASS |
| dovetail_edge_land_mm = 0.5 mm · [picture](solidcraft/edit-06.png) | 5930.50047627031 / 5930.500 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: DOCUMENTED / OPEN

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

Finding: [QF-007-FRAME](../../findings.md) · documented · raw result: failed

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
  "measured": null,
  "step_volume": null,
  "step_fixed_volume": null,
  "step_integration_error": null,
  "problem": "/__w/test.cad.cbf/test.cad.cbf/cases/acrylic_letter/top-frame/model.py:52: MitCAD cannot repeat the step of /__w/test.cad.cbf/test.cad.cbf/cases/acrylic_letter/top-frame/model.py:52, because it cannot cut or join that shape at once. Use a shape without a hole or a round edge of its own, and make those as steps.",
  "assertions": [
    "ASSERT FAILED: {'problem': '/__w/test.cad.cbf/test.cad.cbf/cases/acrylic_letter/top-frame/model.py:52: MitCAD cannot repeat the step of /__w/test.cad.cbf/test.cad.cbf/cases/acrylic_letter/top-frame/model.py:52, because it cannot cut or join that shape at once. Use a shape without a hole or a round edge of its own, and make those as steps.', 'exception': 'NotSupportedError', 'stage': 'build', 'cbf_error': True, 'traceback': None, 'seconds': 0.037}"
  ]
}
```
