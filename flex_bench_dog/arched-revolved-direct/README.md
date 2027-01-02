# arched-revolved-direct

Free/Installed directly edited in the native design, separate from the configuration-table case.

Source: https://github.com/brainboxemb/catalog.cad.cbpf/tree/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/components/flex_bench_dog

```python
"""Full semicircular mouths and direct Free/Installed parameter edits."""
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

# Original datum, collar, head and bottom entry bevel.
rim = Cylinder(d=rim_diameter_mm, h=1.5, anchor=Anchor.BOTTOM)
rim_finished = rim.chamfer(1, Edges.around(rim.bottom))
head = Cylinder(d=hole_diameter_mm, h=above_worktop_mm-1.5,
                anchor=Anchor.BOTTOM).move(z=1.5)
head_finished = head.chamfer(0.6, Edges.around(head.top))
diameter = hole_diameter_mm + interference_mm*(1-installed)
# A revolved straight-sided section permits zero taper in Installed.
with Sketch(Plane.XZ) as stem_profile:
    (Outline(0,-insertion_length_mm)
     .line_to(diameter/2,-insertion_length_mm,name="entry_end")
     .line_to(hole_diameter_mm/2,0,name="stem_wall").line_to(0,0).close())
stem = stem_profile.revolve(Axis.Y)
dog = (rim_finished + head_finished + stem).chamfer(1, Edges.between(stem.face("stem_wall"),stem.face("entry_end")))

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

# The original four XY corner rounds remain below the spring line.
# Each slot has a true half-circle at its mouth, tangent to the two walls.
spring = -4-half
dog = dog - slots.extrude(insertion_length_mm+spring)
with Sketch(Plane.XZ) as arch_x:
    (Outline(-half,-insertion_length_mm).line_to(half,-insertion_length_mm)
     .line_to(half,spring).arc_to(-half,spring,through=(0,-4),name="roof")
     .close())
with Sketch(Plane.YZ) as arch_y:
    (Outline(-half,-insertion_length_mm).line_to(half,-insertion_length_mm)
     .line_to(half,spring).arc_to(-half,spring,through=(0,-4),name="roof")
     .close())
dog = dog - arch_x.extrude(span,centered=True) - arch_y.extrude(span,centered=True)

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
    "volume": 11720.665149080947,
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
        "volume": 11720.665149008573,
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
    "volume": 11720.665149008573,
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
  "step_volume": 11720.662782456158,
  "step_fixed_volume": 11720.659626576964,
  "step_integration_error": 8.140126042372532e-15,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 11720.665149008573 / 11720.665 | PASS |
| installed = 1 · [picture](solidcraft/edit-01.png) | 11663.677711795739 / 11663.678 | PASS |
| installed = 0 · [picture](solidcraft/edit-02.png) | 11720.665149008573 / 11720.665 | PASS |
| installed = 1 · [picture](solidcraft/edit-03.png) | 11663.677711795739 / 11663.678 | PASS |
| installed = 0 · [picture](solidcraft/edit-04.png) | 11720.665149008573 / 11720.665 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 11720.665149080947,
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
        "volume": 11720.665149073564,
        "bounds": [
          [
            -11.0,
            -11.0,
            -20.0
          ],
          [
            11.0,
            11.0,
            20.0
          ]
        ]
      }
    ],
    "volume": 11720.665149073564,
    "bounds": [
      [
        -11.0,
        -11.0,
        -20.0
      ],
      [
        11.0,
        11.0,
        20.0
      ]
    ]
  },
  "step_volume": 11720.66514905999,
  "step_fixed_volume": 11720.66512471511,
  "step_integration_error": 3.1419011233701674e-15,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 11720.665149073564 / 11720.665 | PASS |
| installed = 1 · [picture](mitcad/edit-01.png) | 11663.677711782233 / 11663.678 | PASS |
| installed = 0 · [picture](mitcad/edit-02.png) | 11720.665149073564 / 11720.665 | PASS |
| installed = 1 · [picture](mitcad/edit-03.png) | 11663.677711782233 / 11663.678 | PASS |
| installed = 0 · [picture](mitcad/edit-04.png) | 11720.665149073564 / 11720.665 | PASS |

All local probe coordinates and expected values are in result.json.
