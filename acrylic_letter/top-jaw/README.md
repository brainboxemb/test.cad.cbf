# top-jaw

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
      }
    ],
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
  "step_volume": 1638.5942977710035,
  "step_fixed_volume": 1638.5942979901934,
  "step_integration_error": 7.57045527529389e-12,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 1638.5942977706804 / 1638.594 | PASS |
| dovetail_count = 2 · [picture](solidcraft/edit-01.png) | 1451.663666514655 / 1451.664 | PASS |
| dovetail_count = 3 · [picture](solidcraft/edit-02.png) | 1638.5942977706804 / 1638.594 | PASS |
| dovetail_draft_ratio = 0.11 · [picture](solidcraft/edit-03.png) | 1646.3655768422768 / 1646.366 | PASS |
| dovetail_draft_ratio = 0.1 · [picture](solidcraft/edit-04.png) | 1638.5942977706804 / 1638.594 | PASS |
| dovetail_edge_land_mm = 0.6 mm · [picture](solidcraft/edit-05.png) | 1637.7013803584068 / 1637.701 | PASS |
| dovetail_edge_land_mm = 0.5 mm · [picture](solidcraft/edit-06.png) | 1638.5942977706804 / 1638.594 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: DOCUMENTED / OPEN

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

Finding: [QF-007-JAW](../../findings.md) · documented · raw result: failed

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
  "measured": null,
  "step_volume": null,
  "step_fixed_volume": null,
  "step_integration_error": null,
  "problem": "/__w/test.cad.cbf/test.cad.cbf/cases/acrylic_letter/top-jaw/model.py:38: MitCAD cannot repeat the step of /__w/test.cad.cbf/test.cad.cbf/cases/acrylic_letter/top-jaw/model.py:38, because it cannot cut or join that shape at once. Use a shape without a hole or a round edge of its own, and make those as steps.",
  "assertions": [
    "ASSERT FAILED: {'problem': '/__w/test.cad.cbf/test.cad.cbf/cases/acrylic_letter/top-jaw/model.py:38: MitCAD cannot repeat the step of /__w/test.cad.cbf/test.cad.cbf/cases/acrylic_letter/top-jaw/model.py:38, because it cannot cut or join that shape at once. Use a shape without a hole or a round edge of its own, and make those as steps.', 'exception': 'NotSupportedError', 'stage': 'build', 'cbf_error': True, 'traceback': None, 'seconds': 0.014}"
  ]
}
```
