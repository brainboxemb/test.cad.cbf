# vertical-jaw

Original three inward teeth and lower-stop notch, all final rounds and native clearance edits.

Source: https://github.com/brainboxemb/catalog.cad.cbpf/tree/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/components/acrylic_letter_clamp

```python
"""Original three-tooth retaining jaw with the lower-stop notch and final rounds."""
from cbf import Edges, Outline, Parameter, Plane, Sketch

side_wall_mm = Parameter(5)
fillet_radius_mm = Parameter(0.2)
dovetail_side_clearance_mm = Parameter(0.24)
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

model = jaw.fillet(
    fillet_radius_mm,
    Edges.around(blank.side), Edges.around(blank.top), Edges.around(blank.bottom),
    *(Edges.around(tooth.side) for tooth in teeth),
    Edges.around(notch_tool.side),
)
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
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
    ],
    "solids": 1,
    "error": null,
    "parts": []
  },
  "measured": {
    "solids": 1,
    "parts": [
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
      }
    ],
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
  "step_volume": 2392.8859776493664,
  "step_fixed_volume": 2392.885955968155,
  "step_integration_error": 5.836379276709741e-10,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 2392.885972610915 / 2392.886 | PASS |
| side_wall_mm = 6 mm · [picture](solidcraft/edit-01.png) | 2835.2556367064294 / 2835.256 | PASS |
| side_wall_mm = 5 mm · [picture](solidcraft/edit-02.png) | 2392.885972610915 / 2392.886 | PASS |
| fillet_radius_mm = 0.15 mm · [picture](solidcraft/edit-03.png) | 2394.4127540535296 / 2394.413 | PASS |
| fillet_radius_mm = 0.2 mm · [picture](solidcraft/edit-04.png) | 2392.885972610915 / 2392.886 | PASS |
| dovetail_side_clearance_mm = 0.16 mm · [picture](solidcraft/edit-05.png) | 2412.959572620818 / 2412.960 | PASS |
| dovetail_side_clearance_mm = 0.32 mm · [picture](solidcraft/edit-06.png) | 2372.8123724154943 / 2372.812 | PASS |
| dovetail_side_clearance_mm = 0.24 mm · [picture](solidcraft/edit-07.png) | 2392.885972610915 / 2392.886 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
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
    ],
    "solids": 1,
    "error": null,
    "parts": []
  },
  "measured": {
    "solids": 1,
    "parts": [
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
      }
    ],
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
  "step_volume": 2392.8859730453737,
  "step_fixed_volume": 2392.8859730453682,
  "step_integration_error": 9.089542042561013e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 2392.8859730453223 / 2392.886 | PASS |
| side_wall_mm = 6 mm · [picture](mitcad/edit-01.png) | 2835.2556367612783 / 2835.256 | PASS |
| side_wall_mm = 5 mm · [picture](mitcad/edit-02.png) | 2392.8859730453223 / 2392.886 | PASS |
| fillet_radius_mm = 0.15 mm · [picture](mitcad/edit-03.png) | 2394.412753511919 / 2394.413 | PASS |
| fillet_radius_mm = 0.2 mm · [picture](mitcad/edit-04.png) | 2392.8859730453223 / 2392.886 | PASS |
| dovetail_side_clearance_mm = 0.16 mm · [picture](mitcad/edit-05.png) | 2412.95957304218 / 2412.960 | PASS |
| dovetail_side_clearance_mm = 0.32 mm · [picture](mitcad/edit-06.png) | 2372.8123730484613 / 2372.812 | PASS |
| dovetail_side_clearance_mm = 0.24 mm · [picture](mitcad/edit-07.png) | 2392.8859730453223 / 2392.886 | PASS |

All local probe coordinates and expected values are in result.json.
