# rounded-after-cut

Experimental continuous R0.5 slot roof; unchanged 4 mm root and XY corner rounds.

Source: https://github.com/brainboxemb/catalog.cad.cbpf/tree/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/components/flex_bench_dog

```python
"""Same R0.5 roof target: round the roof/wall edges after cutting the cross."""
from math import sqrt, cos, sin, radians
from cbf import (Anchor, Axis, Cone, Configuration, Configurations, Cylinder,
                 Edges, Outline, Parameter, Plane, Sketch, Type)

hole_diameter_mm = Parameter(20)
interference_mm = Parameter(0.2)
rim_diameter_mm = Parameter(22)
above_worktop_mm = Parameter(20)
insertion_length_mm = Parameter(20)
slot_width_mm = Parameter(1.5)
slot_corner_radius_mm = Parameter(0.5)
installed = Parameter(0, Type.COUNT)

slot_roof_radius_mm = Parameter(0.5)

# Original datum, collar, head and bottom entry bevel.
rim = Cylinder(d=rim_diameter_mm, h=1.5, anchor=Anchor.BOTTOM)
rim_finished = rim.chamfer(1, Edges.around(rim.bottom))
head = Cylinder(d=hole_diameter_mm, h=above_worktop_mm-1.5,
                anchor=Anchor.BOTTOM).move(z=1.5)
head_finished = head.chamfer(0.6, Edges.around(head.top))
diameter = hole_diameter_mm + interference_mm*(1-installed)
stem = Cone(d=diameter, top_d=hole_diameter_mm, h=insertion_length_mm,
            anchor=Anchor.BOTTOM).move(z=-insertion_length_mm)
dog = (rim_finished + head_finished + stem).chamfer(1, Edges.around(stem.bottom))

span = hole_diameter_mm + interference_mm + 2
half = slot_width_mm/2
arm = (span-slot_width_mm)/2
r = slot_corner_radius_mm
with Sketch(Plane.XY.offset(-insertion_length_mm)) as slots:
    (Outline(-span/2,-half)
     .right(arm,radius=r).down(arm).right(slot_width_mm)
     .up(arm,radius=r).right(arm).up(slot_width_mm)
     .left(arm,radius=r).up(arm).left(slot_width_mm)
     .down(arm,radius=r).left(arm).close())

cutter = slots.extrude(insertion_length_mm-4)
dog = dog - cutter
dog = dog.fillet(slot_roof_radius_mm, Edges.between(cutter.top,cutter.side),
                 tangent_chain=True)

# Original regular cube logo, with three uncut diamond islands.
# Construct the same point-up hexagon and three inset rhombi explicitly.
def polygon(points):
    """Draw a closed outline in the current sketch."""
    path = Outline(*points[0])
    for point in points[1:]:
        path.line_to(*point)
    return path.close()

def turn(points):
    """Rotate the original flat-top artwork 90 degrees about Z."""
    return [(-y,x) for x,y in points]

h = 4*sqrt(3)/2
w = 0.6
i = w/sqrt(3)
a = (h+w/2)/(sqrt(3)/2)
upper = [(-i/2,w/2),(2-3*i/2,h-w/2),(-2+i/2,h-w/2),(-4+3*i/2,w/2)]
with Sketch(Plane.XY.offset(above_worktop_mm)) as logo:
    outer = polygon([(a*cos(radians(t)),a*sin(radians(t))) for t in range(30,390,60)])
    right = polygon(turn([(i,0),(2,h-w),(4-i,0),(2,-h+w)]))
    left_upper = polygon(turn(upper))
    left_lower = polygon(turn([(x,-y) for x,y in reversed(upper)]))
    # CBF requires explicit holes rather than inferring them from nesting.
    engraving = outer - right - left_upper - left_lower
model = dog - logo.extrude(-0.6)
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 11715.368438255495,
    "bounds": [
      [
        -11.0,
        -11.0,
        -20
      ],
      [
        11.0,
        11.0,
        20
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
        "volume": 11715.368438542613,
        "bounds": [
          [
            -11.000000000000002,
            -11.0,
            -20.00000000000009
          ],
          [
            11.0,
            11.000000000000002,
            20.00000000000015
          ]
        ]
      }
    ],
    "volume": 11715.368438542613,
    "bounds": [
      [
        -11.000000000000002,
        -11.0,
        -20.00000000000009
      ],
      [
        11.0,
        11.000000000000002,
        20.00000000000015
      ]
    ]
  },
  "step_volume": 11715.365988290096,
  "step_fixed_volume": 11715.365778014293,
  "step_integration_error": 8.919141735295333e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 11715.368438542613 / 11715.368 | PASS |
| hole_diameter_mm = 19.9 mm · [picture](solidcraft/edit-01.png) | 11599.401972454347 / 11599.402 | PASS |
| hole_diameter_mm = 20 mm · [picture](solidcraft/edit-02.png) | 11715.368438542613 / 11715.368 | PASS |
| interference_mm = 0.3 mm · [picture](solidcraft/edit-03.png) | 11744.013869942963 / 11744.014 | PASS |
| interference_mm = 0.2 mm · [picture](solidcraft/edit-04.png) | 11715.368438542613 / 11715.368 | PASS |
| rim_diameter_mm = 22.2 mm · [picture](solidcraft/edit-05.png) | 11725.468658923903 / 11725.469 | PASS |
| rim_diameter_mm = 22 mm · [picture](solidcraft/edit-06.png) | 11715.368438542613 / 11715.368 | PASS |
| slot_width_mm = 1.6 mm · [picture](solidcraft/edit-07.png) | 11656.313592085537 / 11656.314 | PASS |
| slot_width_mm = 1.5 mm · [picture](solidcraft/edit-08.png) | 11715.368438542613 / 11715.368 | PASS |
| slot_corner_radius_mm = 0.6 mm · [picture](solidcraft/edit-09.png) | 11713.848430823276 / 11713.848 | PASS |
| slot_corner_radius_mm = 0.5 mm · [picture](solidcraft/edit-10.png) | 11715.368438542613 / 11715.368 | PASS |
| above_worktop_mm = 25 mm · [picture](solidcraft/edit-11.png) | 13286.164765337506 / 13286.165 | PASS |
| above_worktop_mm = 20 mm · [picture](solidcraft/edit-12.png) | 11715.368438542613 / 11715.368 | PASS |
| insertion_length_mm = 15 mm · [picture](solidcraft/edit-13.png) | 10419.939747388886 / 10419.940 | PASS |
| above_worktop_mm = 25 mm · [picture](solidcraft/edit-14.png) | 11990.736074183782 / 11990.736 | PASS |
| above_worktop_mm = 20 mm · [picture](solidcraft/edit-15.png) | 10419.939747388886 / 10419.940 | PASS |
| insertion_length_mm = 20 mm · [picture](solidcraft/edit-16.png) | 11715.368438542613 / 11715.368 | PASS |
| slot_roof_radius_mm = 0.6 mm · [picture](solidcraft/edit-17.png) | 11717.123212680192 / 11717.123 | PASS |
| slot_roof_radius_mm = 0.5 mm · [picture](solidcraft/edit-18.png) | 11715.368438542613 / 11715.368 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 11715.368438255495,
    "bounds": [
      [
        -11.0,
        -11.0,
        -20
      ],
      [
        11.0,
        11.0,
        20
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
        "volume": 11715.36844688957,
        "bounds": [
          [
            -11.0,
            -11.0,
            -20.000000000000004
          ],
          [
            11.0,
            11.0,
            20.0
          ]
        ]
      }
    ],
    "volume": 11715.36844688957,
    "bounds": [
      [
        -11.0,
        -11.0,
        -20.000000000000004
      ],
      [
        11.0,
        11.0,
        20.0
      ]
    ]
  },
  "step_volume": 11715.368435230746,
  "step_fixed_volume": 11715.368446348028,
  "step_integration_error": 1.0704330410344697e-14,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 11715.36844688957 / 11715.368 | PASS |
| hole_diameter_mm = 19.9 mm · [picture](mitcad/edit-01.png) | 11599.40198084712 / 11599.402 | PASS |
| hole_diameter_mm = 20 mm · [picture](mitcad/edit-02.png) | 11715.36844688957 / 11715.368 | PASS |
| interference_mm = 0.3 mm · [picture](mitcad/edit-03.png) | 11744.013877718584 / 11744.014 | PASS |
| interference_mm = 0.2 mm · [picture](mitcad/edit-04.png) | 11715.36844688957 / 11715.368 | PASS |
| rim_diameter_mm = 22.2 mm · [picture](mitcad/edit-05.png) | 11725.468667270905 / 11725.469 | PASS |
| rim_diameter_mm = 22 mm · [picture](mitcad/edit-06.png) | 11715.36844688957 / 11715.368 | PASS |
| slot_width_mm = 1.6 mm · [picture](mitcad/edit-07.png) | 11656.313599024714 / 11656.314 | PASS |
| slot_width_mm = 1.5 mm · [picture](mitcad/edit-08.png) | 11715.36844688957 / 11715.368 | PASS |
| slot_corner_radius_mm = 0.6 mm · [picture](mitcad/edit-09.png) | 11713.84843937485 / 11713.848 | PASS |
| slot_corner_radius_mm = 0.5 mm · [picture](mitcad/edit-10.png) | 11715.36844688957 / 11715.368 | PASS |
| above_worktop_mm = 25 mm · [picture](mitcad/edit-11.png) | 13286.164773675237 / 13286.165 | PASS |
| above_worktop_mm = 20 mm · [picture](mitcad/edit-12.png) | 11715.36844688957 / 11715.368 | PASS |
| insertion_length_mm = 15 mm · [picture](mitcad/edit-13.png) | 10419.939751650922 / 10419.940 | PASS |
| above_worktop_mm = 25 mm · [picture](mitcad/edit-14.png) | 11990.736078439164 / 11990.736 | PASS |
| above_worktop_mm = 20 mm · [picture](mitcad/edit-15.png) | 10419.939751650922 / 10419.940 | PASS |
| insertion_length_mm = 20 mm · [picture](mitcad/edit-16.png) | 11715.36844688957 / 11715.368 | PASS |
| slot_roof_radius_mm = 0.6 mm · [picture](mitcad/edit-17.png) | 11717.123217952283 / 11717.123 | PASS |
| slot_roof_radius_mm = 0.5 mm · [picture](mitcad/edit-18.png) | 11715.36844688957 / 11715.368 | PASS |

All local probe coordinates and expected values are in result.json.
