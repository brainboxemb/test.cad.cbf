# vertical-rail

Original side rail, four retaining-pad locations across the pair, inward entry and outer stop sockets.

Source: https://github.com/brainboxemb/catalog.cad.cbpf/tree/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/components/acrylic_letter_clamp

```python
"""Original inward-insertion rail with hook pads, entry sockets and bridge sockets."""
from cbf import Edges, Outline, Parameter, Plane, Rectangle, Sketch

side_wall_mm = Parameter(5)
fillet_radius_mm = Parameter(0.2)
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
model = rail.fillet(
    fillet_radius_mm,
    Edges.around(blank.side), Edges.around(blank.top), Edges.around(blank.bottom),
    Edges.around(pads.side), Edges.around(pads.top),
    Edges.around(entry.side), Edges.around(entry.top),
    Edges.around(visible.side), Edges.around(bridge_tool.side),
)
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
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
    ],
    "solids": 1,
    "error": null,
    "parts": []
  },
  "measured": {
    "solids": 1,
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
      }
    ],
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
  "step_volume": 3268.7690626107365,
  "step_fixed_volume": 3268.768496321166,
  "step_integration_error": 6.897920844460934e-10,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 3268.7690973547133 / 3268.769 | PASS |
| side_wall_mm = 6 mm · [picture](solidcraft/edit-01.png) | 3787.826761276137 / 3787.827 | PASS |
| side_wall_mm = 5 mm · [picture](solidcraft/edit-02.png) | 3268.7690973547133 / 3268.769 | PASS |
| fillet_radius_mm = 0.15 mm · [picture](solidcraft/edit-03.png) | 3271.1800448843687 / 3271.180 | PASS |
| fillet_radius_mm = 0.2 mm · [picture](solidcraft/edit-04.png) | 3268.7690973547133 / 3268.769 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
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
    ],
    "solids": 1,
    "error": null,
    "parts": []
  },
  "measured": {
    "solids": 1,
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
      }
    ],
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
  "step_volume": 3268.769098655224,
  "step_fixed_volume": 3268.7690986552057,
  "step_integration_error": 4.678940627065659e-15,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 3268.769098655144 / 3268.769 | PASS |
| side_wall_mm = 6 mm · [picture](mitcad/edit-01.png) | 3787.8267623447778 / 3787.827 | PASS |
| side_wall_mm = 5 mm · [picture](mitcad/edit-02.png) | 3268.769098655144 / 3268.769 | PASS |
| fillet_radius_mm = 0.15 mm · [picture](mitcad/edit-03.png) | 3271.180048153984 / 3271.180 | PASS |
| fillet_radius_mm = 0.2 mm · [picture](mitcad/edit-04.png) | 3268.769098655144 / 3268.769 | PASS |

All local probe coordinates and expected values are in result.json.
