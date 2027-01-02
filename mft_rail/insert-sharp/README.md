# insert-sharp

Original insert outline, clip pairs and selective lip-root rounds.

Source: https://github.com/brainboxemb/catalog.cad.cbpf/tree/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/assemblies/simple_mft_assembly/

```python
"""Original MFT rail corner insert; insert-sharp geometry route."""
from cbf import Edges, Outline, Parameter, Plane, Sketch

outer_radius_mm = Parameter(18)
body_height_mm = Parameter(26.6)
notch_entry_mm = Parameter(3.2)
notch_length_mm = Parameter(10)
notch_radius_mm = Parameter(1.2)
lip_height_mm = Parameter(17.5)
lug_height_mm = Parameter(12)
lip_root_fillet_mm = Parameter(0.8)

# Original bottom-origin quarter circle and semicircular diagonal relief.
diagonal = 2**-0.5
e = notch_entry_mm * diagonal
end = (notch_entry_mm + notch_length_mm) * diagonal
r = notch_radius_mm * diagonal
outer = outer_radius_mm
with Sketch(Plane.XY) as outline:
    (Outline(-outer, 0).line_to(-2*e, 0, name="rail_x")
     .line_to(-e-r, -e+r).line_to(-end-r, -end+r)
     .arc_to(-end+r, -end-r, through=(-end-r, -end-r), name="notch")
     .line_to(-e+r, -e-r).line_to(0, -2*e)
     .line_to(0, -outer, name="rail_y")
     .arc_to(-outer, 0, through=(-outer*diagonal, -outer*diagonal), name="outside")
     .close())
core = outline.extrude(body_height_mm)


def clip(points, names, height, reflected=False):
    """Draw the original lip or lug, in either perpendicular rail interface."""
    if reflected:
        points = [(y,x) for x,y in points]
    with Sketch(Plane.XY.offset((body_height_mm-height)/2)) as profile:
        path = Outline(*points[0])
        for point, name in zip(points[1:], names[:-1]):
            path.line_to(*point, name=name)
        path.close(name=names[-1])
    return profile.extrude(height)


lip_points = [(-1,-16.5),(4.5,-16.5),(5.5,-15.5),(5.5,-13.3),(-1,-13.3)]
lip_names = ("outer","lead_in","end","inner","overlap")
lug_points = [(0.5,-16),(0.5,-18.25),(3.3,-18.25),(4.5,-16.5),(4.5,-16)]
lug_names = ("root","outer","bevel","end","inner")
lip_y = clip(lip_points, lip_names, lip_height_mm)
lug_y = clip(lug_points, lug_names, lug_height_mm)
lip_x = clip(lip_points, lip_names, lip_height_mm, reflected=True)
lug_x = clip(lug_points, lug_names, lug_height_mm, reflected=True)
model = core + lip_y + lip_x + lug_y + lug_x
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 6539.2237489230165,
    "bounds": [
      [
        -18.25,
        -18.25,
        0
      ],
      [
        5.5,
        5.5,
        26.6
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
        "volume": 6539.223748922255,
        "bounds": [
          [
            -18.25,
            -18.25,
            0.0
          ],
          [
            5.5,
            5.5,
            26.6
          ]
        ]
      }
    ],
    "volume": 6539.223748922255,
    "bounds": [
      [
        -18.25,
        -18.25,
        0.0
      ],
      [
        5.5,
        5.5,
        26.6
      ]
    ]
  },
  "step_volume": 6539.223748922256,
  "step_fixed_volume": 6539.223748922256,
  "step_integration_error": 3.6960582753004157e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 6539.223748922255 / 6539.224 | PASS |
| notch_length_mm = 11 mm · [picture](solidcraft/edit-01.png) | 6475.383748922174 / 6475.384 | PASS |
| notch_length_mm = 10 mm · [picture](solidcraft/edit-02.png) | 6539.223748922255 / 6539.224 | PASS |
| notch_radius_mm = 1.3 mm · [picture](solidcraft/edit-03.png) | 6475.577953348964 / 6475.578 | PASS |
| notch_radius_mm = 1.2 mm · [picture](solidcraft/edit-04.png) | 6539.223748922255 / 6539.224 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 6539.2237489230165,
    "bounds": [
      [
        -18.25,
        -18.25,
        0
      ],
      [
        5.5,
        5.5,
        26.6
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
        "volume": 6539.223748927968,
        "bounds": [
          [
            -18.25,
            -18.25,
            0.0
          ],
          [
            5.5,
            5.5,
            26.6
          ]
        ]
      }
    ],
    "volume": 6539.223748927968,
    "bounds": [
      [
        -18.25,
        -18.25,
        0.0
      ],
      [
        5.5,
        5.5,
        26.6
      ]
    ]
  },
  "step_volume": 6539.223748928564,
  "step_fixed_volume": 6539.223748928128,
  "step_integration_error": 3.205644096688688e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 6539.223748927968 / 6539.224 | PASS |
| notch_length_mm = 11 mm · [picture](mitcad/edit-01.png) | 6475.383748927886 / 6475.384 | PASS |
| notch_length_mm = 10 mm · [picture](mitcad/edit-02.png) | 6539.223748927968 / 6539.224 | PASS |
| notch_radius_mm = 1.3 mm · [picture](mitcad/edit-03.png) | 6475.577953354679 / 6475.578 | PASS |
| notch_radius_mm = 1.2 mm · [picture](mitcad/edit-04.png) | 6539.223748927968 / 6539.224 | PASS |

All local probe coordinates and expected values are in result.json.
