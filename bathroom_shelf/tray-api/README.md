# tray-api

Complete printed part with original or normal-offset dovetail section.

Source: https://github.com/brainboxemb/catalog.cad.cbpf/tree/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/subassemblies/bathroom_gap_shelf/

```python
"""Complete catalog tray; CBF Dovetail design candidate."""
from cbf import (Axis, Box, Component, Cylinder, Dovetail, Edges, Linear, Outline,
                 Parameter, Plane, Rectangle, Rectangular, Sketch, Slot, cadmath)
gap_mm = Parameter(140)
bracket_width_mm = Parameter(18)
overlap_mm = Parameter(20)
shelf_length_mm = Parameter(220)
board_thickness_mm = Parameter(7)
rim_height_mm = Parameter(3)
rim_width_mm = Parameter(2.5)
bracket_spacing_mm = Parameter(130)
dovetail_clearance_mm = Parameter(0.3)

def polygon(points, radii=None):
    """Draw a closed profile, with radii assigned to its vertices."""
    radii = radii or {}
    path = Outline(*points[0])
    for i, point in enumerate(points[1:], 1):
        path.line_to(*point, radius=radii.get(i))
    path.close(radius=radii.get(0))


def opening(x, z, width, height, thickness):
    """Cut a rounded opening through the complete support thickness."""
    with Sketch(Plane.XZ) as profile:
        Rectangle(width, height, radius=4).at(x=x, y=z)
    return profile.extrude(thickness+2, centered=True)

def build_tray():
    """Complete original tray, including both blind grooves and all pad seats."""
    end = gap_mm + overlap_mm - 5
    width = end - 1
    center = (end+1)/2
    height = board_thickness_mm + rim_height_mm
    with Sketch(Plane.XY) as outline:
        Rectangle(width, shelf_length_mm, radius=5).at(x=center)
    board = outline.extrude(height)
    with Sketch(Plane.XY.offset(height)) as recess:
        Rectangle(width-2*rim_width_mm, shelf_length_mm-2*rim_width_mm,
                  radius=5-rim_width_mm).at(x=center)
    board = board - recess.extrude(-rim_height_mm)
    length = gap_mm - 6 + 0.5 - 5
    # CBF measures clearance normal to every flank, unlike the original
    # horizontal/vertical allowance; this is a separately checked design.
    slide = Dovetail(bracket_width_mm*2/3,3.1,lip=0.6,
                     angle=cadmath.atan(2.5/(bracket_width_mm/3-3.5)),
                     clearance=dovetail_clearance_mm,radius=0.2)
    groove = slide.groove(length).rotate(x=180).move(x=length/2,y=-bracket_spacing_mm/2)
    board = (board-groove).pattern(groove, Linear(2, y=bracket_spacing_mm))
    pocket = Cylinder(d=8.4,h=1.5).at(x=gap_mm+overlap_mm/2-5,
                                     y=-shelf_length_mm/2+30,z=0.25)
    return (board-pocket).pattern(pocket, Linear(3,y=(shelf_length_mm-60)/2))

model = build_tray()
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 232775.825765511,
    "bounds": [
      [
        1,
        -110,
        0
      ],
      [
        155,
        110,
        10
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
        "volume": 232775.8257655114,
        "bounds": [
          [
            0.9999999999999999,
            -110.0,
            -1.1379786002407855e-14
          ],
          [
            155.0,
            110.0,
            10.0
          ]
        ]
      }
    ],
    "volume": 232775.8257655114,
    "bounds": [
      [
        0.9999999999999999,
        -110.0,
        -1.1379786002407855e-14
      ],
      [
        155.0,
        110.0,
        10.0
      ]
    ]
  },
  "step_volume": 232775.82576551154,
  "step_fixed_volume": 232775.8257655115,
  "step_integration_error": 2.101866319880038e-15,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 232775.8257655114 / 232775.826 | PASS |
| gap_mm = 145 mm · [picture](solidcraft/edit-01.png) | 240179.05866619613 / 240179.059 | PASS |
| gap_mm = 140 mm · [picture](solidcraft/edit-02.png) | 232775.8257655114 / 232775.826 | PASS |
| bracket_spacing_mm = 136 mm · [picture](solidcraft/edit-03.png) | 232775.82576551137 / 232775.826 | PASS |
| bracket_spacing_mm = 130 mm · [picture](solidcraft/edit-04.png) | 232775.8257655114 / 232775.826 | PASS |
| board_thickness_mm = 8 mm · [picture](solidcraft/edit-05.png) | 266634.3655818511 / 266634.366 | PASS |
| board_thickness_mm = 7 mm · [picture](solidcraft/edit-06.png) | 232775.8257655114 / 232775.826 | PASS |
| dovetail_clearance_mm = 0.4 mm · [picture](solidcraft/edit-07.png) | 232235.31593535104 / 232235.316 | PASS |
| dovetail_clearance_mm = 0.3 mm · [picture](solidcraft/edit-08.png) | 232775.8257655114 / 232775.826 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 232775.825765511,
    "bounds": [
      [
        1,
        -110,
        0
      ],
      [
        155,
        110,
        10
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
        "volume": 232775.8257655113,
        "bounds": [
          [
            1.0,
            -110.0,
            0.0
          ],
          [
            155.0,
            110.0,
            10.0
          ]
        ]
      }
    ],
    "volume": 232775.8257655113,
    "bounds": [
      [
        1.0,
        -110.0,
        0.0
      ],
      [
        155.0,
        110.0,
        10.0
      ]
    ]
  },
  "step_volume": 232775.82576548905,
  "step_fixed_volume": 232775.8257654894,
  "step_integration_error": 3.065221716491666e-15,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 232775.8257655113 / 232775.826 | PASS |
| gap_mm = 145 mm · [picture](mitcad/edit-01.png) | 240179.05866619604 / 240179.059 | PASS |
| gap_mm = 140 mm · [picture](mitcad/edit-02.png) | 232775.8257655113 / 232775.826 | PASS |
| bracket_spacing_mm = 136 mm · [picture](mitcad/edit-03.png) | 232775.82576551137 / 232775.826 | PASS |
| bracket_spacing_mm = 130 mm · [picture](mitcad/edit-04.png) | 232775.8257655113 / 232775.826 | PASS |
| board_thickness_mm = 8 mm · [picture](mitcad/edit-05.png) | 266634.36558185087 / 266634.366 | PASS |
| board_thickness_mm = 7 mm · [picture](mitcad/edit-06.png) | 232775.8257655113 / 232775.826 | PASS |
| dovetail_clearance_mm = 0.4 mm · [picture](mitcad/edit-07.png) | 232235.3159353511 / 232235.316 | PASS |
| dovetail_clearance_mm = 0.3 mm · [picture](mitcad/edit-08.png) | 232775.8257655113 / 232775.826 | PASS |

All local probe coordinates and expected values are in result.json.
