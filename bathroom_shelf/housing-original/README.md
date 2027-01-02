# housing-original

Complete printed part with original or normal-offset dovetail section.

Source: https://github.com/brainboxemb/catalog.cad.cbpf/tree/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/subassemblies/bathroom_gap_shelf/

```python
"""Complete catalog housing; original section geometry."""
from cbf import (Axis, Box, Component, Cylinder, Dovetail, Edges, Linear, Outline,
                 Parameter, Plane, Rectangle, Rectangular, Sketch, Slot, cadmath)
gap_mm = Parameter(140)
drop_mm = Parameter(120)
bracket_width_mm = Parameter(18)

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

def cheek():
    """The original 6 mm cheek, guide slot and six patterned windows."""
    thickness = bracket_width_mm/3
    with Sketch(Plane.XZ) as outline:
        polygon([(5,-drop_mm+2),(gap_mm-39,-drop_mm+2),
                 (gap_mm-24,-16),(5,-16)],{1:2})
    plate = outline.extrude(thickness,centered=True)
    with Sketch(Plane.XZ) as profile:
        Slot((17.5**2+70**2)**0.5+8.5,8.5).rotate(cadmath.atan(4)).at(x=gap_mm-47.25,y=-71)
    plate = plate-profile.extrude(thickness+2,centered=True)
    cutter = opening(24,-100,16,18,thickness)
    return (plate-cutter).pattern(cutter,Rectangular(2,3,x=32,z=32))


def bevel_wall(plate):
    """Two original 1 mm corner reliefs at the wall contact."""
    for z, direction in ((-16,-1),(-drop_mm+2,1)):
        with Sketch(Plane.XZ) as profile:
            polygon([(5,z),(6,z),(5,z+direction)])
        plate = plate-profile.extrude(8*bracket_width_mm/3+4,centered=True)
    return plate

def build_housing():
    """Original B1 wall bridge and three short keys, then wall pad recesses."""
    plate = cheek()
    thickness = bracket_width_mm/3
    space = 2*thickness+0.6
    mating = thickness/2+space
    plate = plate+Box(5,space+0.5,drop_mm-18).at(
        x=7.5,y=thickness/2+(space-0.5)/2,z=(-drop_mm+2-16)/2)
    for z in (-108,-76,-44):
        with Sketch(Plane.XY.offset(z)) as profile:
            polygon([(7.3,mating-0.5),(9.7,mating-0.5),(9.7,mating),
                     (10.6,mating+3),(6.4,mating+3),(7.3,mating)],{3:0.35,4:0.35})
        key = profile.extrude(22)
        plate = plate+key
    plate = bevel_wall(plate)
    pocket = Cylinder(d=8.4,h=1.5,axis=Axis.X).at(x=5.25,y=thickness+0.3,z=-100)
    return (plate-pocket).pattern(pocket,Linear(3,z=32))

model = build_housing()
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 56332.3397076,
    "bounds": [
      [
        5,
        -3,
        -118
      ],
      [
        116,
        18.6,
        -16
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
        "volume": 56332.33970762913,
        "bounds": [
          [
            5.0,
            -3.0,
            -118.0
          ],
          [
            116.0,
            18.6,
            -16.0
          ]
        ]
      }
    ],
    "volume": 56332.33970762913,
    "bounds": [
      [
        5.0,
        -3.0,
        -118.0
      ],
      [
        116.0,
        18.6,
        -16.0
      ]
    ]
  },
  "step_volume": 56332.33970762914,
  "step_fixed_volume": 56332.33970762914,
  "step_integration_error": 4.3308139912511566e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 56332.33970762913 / 56332.340 | PASS |
| gap_mm = 145 mm · [picture](solidcraft/edit-01.png) | 59392.33970762915 / 59392.340 | PASS |
| gap_mm = 140 mm · [picture](solidcraft/edit-02.png) | 56332.33970762913 / 56332.340 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 56332.3397076,
    "bounds": [
      [
        5,
        -3,
        -118
      ],
      [
        116,
        18.6,
        -16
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
        "volume": 56332.33970762914,
        "bounds": [
          [
            5.0,
            -3.0000000000000036,
            -118.0
          ],
          [
            116.0,
            18.6,
            -16.0
          ]
        ]
      }
    ],
    "volume": 56332.33970762914,
    "bounds": [
      [
        5.0,
        -3.0000000000000036,
        -118.0
      ],
      [
        116.0,
        18.6,
        -16.0
      ]
    ]
  },
  "step_volume": 56332.339707621424,
  "step_fixed_volume": 56332.339707621315,
  "step_integration_error": 4.2937197529366733e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 56332.33970762914 / 56332.340 | PASS |
| gap_mm = 145 mm · [picture](mitcad/edit-01.png) | 59392.33970762914 / 59392.340 | PASS |
| gap_mm = 140 mm · [picture](mitcad/edit-02.png) | 56332.33970762914 / 56332.340 | PASS |

All local probe coordinates and expected values are in result.json.
