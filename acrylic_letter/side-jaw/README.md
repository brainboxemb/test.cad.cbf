# side-jaw

Original side-dovetail jaw, all 27 prism edges rounded, with rail-extension and radius edits.

Source: https://github.com/brainboxemb/catalog.cad.cbpf/tree/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/components/acrylic_letter_clamp

```python
"""Original side-guide jaw, with the original radius on every prism edge."""
from cbf import Edges, Outline, Parameter, Plane, Sketch

rail_extension_mm = Parameter(4)
fillet_radius_mm = Parameter(0.2)

mouth = 33.2 + rail_extension_mm
face = mouth + 0.2
root = mouth - 3 + 0.2
center = 11
root_half = 2.4 - 0.2 / 3 - 0.2
neck_half = 1.4 - 0.2 / 3 - 0.2

with Sketch(Plane.XZ) as section:
    (
        Outline(root, center - root_half)
        .line_to(face, center - neck_half, name="lower_flank")
        .line_to(face + 3, center - neck_half, name="base")
        .line_to(face + 3, 18.2, name="outer")
        .line_to(28, 18.2, name="lip_top")
        .line_to(28, 16.2, name="lip_tip")
        .line_to(face, 16.2, name="lip_bottom")
        .line_to(face, center + neck_half, name="neck")
        .line_to(root, center + root_half, name="upper_flank")
        .close(name="root")
    )

jaw = section.extrude(54, centered=True)
# CBF has no all-edge selector at this revision (#78). A nine-sided
# prism has nine longitudinal edges and eighteen end edges. Select all
# 27 explicitly in one native fillet; no rounds are omitted.
names = ("lower_flank", "base", "outer", "lip_top", "lip_tip",
         "lip_bottom", "neck", "upper_flank", "root")
model = jaw.fillet(
    fillet_radius_mm,
    *(Edges.between(jaw.face(a), jaw.face(b))
      for a, b in zip(names, names[1:] + names[:1])),
    *(Edges.between(jaw.face(name), cap)
      for name in names for cap in (jaw.top, jaw.bottom)),
)
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 2891.225982716869,
    "bounds": [
      [
        28,
        -27,
        8.944151844011227
      ],
      [
        40.4,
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
        "volume": 2891.2259827025796,
        "bounds": [
          [
            28.0,
            -27.000000000000007,
            8.944151844011555
          ],
          [
            40.4,
            27.000000000000004,
            18.2
          ]
        ]
      }
    ],
    "volume": 2891.2259827025796,
    "bounds": [
      [
        28.0,
        -27.000000000000007,
        8.944151844011555
      ],
      [
        40.4,
        27.000000000000004,
        18.2
      ]
    ]
  },
  "step_volume": 2891.225982702579,
  "step_fixed_volume": 2891.2259829337545,
  "step_integration_error": 3.678981724861091e-12,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 2891.2259827025796 / 2891.226 | PASS |
| rail_extension_mm = 5 mm · [picture](solidcraft/edit-01.png) | 2999.1916464087226 / 2999.192 | PASS |
| rail_extension_mm = 4 mm · [picture](solidcraft/edit-02.png) | 2891.2259827025796 / 2891.226 | PASS |
| fillet_radius_mm = 0.15 mm · [picture](solidcraft/edit-03.png) | 2892.6116219608125 / 2892.612 | PASS |
| fillet_radius_mm = 0.2 mm · [picture](solidcraft/edit-04.png) | 2891.2259827025796 / 2891.226 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 2891.225982716869,
    "bounds": [
      [
        28,
        -27,
        8.944151844011227
      ],
      [
        40.4,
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
        "volume": 2891.2259827025796,
        "bounds": [
          [
            28.0,
            -27.000000000000007,
            8.944151844011557
          ],
          [
            40.400000000000006,
            27.0,
            18.2
          ]
        ]
      }
    ],
    "volume": 2891.2259827025796,
    "bounds": [
      [
        28.0,
        -27.000000000000007,
        8.944151844011557
      ],
      [
        40.400000000000006,
        27.0,
        18.2
      ]
    ]
  },
  "step_volume": 2891.225982702741,
  "step_fixed_volume": 2891.225982702742,
  "step_integration_error": 5.455224002627302e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 2891.2259827025796 / 2891.226 | PASS |
| rail_extension_mm = 5 mm · [picture](mitcad/edit-01.png) | 2999.191646408721 / 2999.192 | PASS |
| rail_extension_mm = 4 mm · [picture](mitcad/edit-02.png) | 2891.2259827025796 / 2891.226 | PASS |
| fillet_radius_mm = 0.15 mm · [picture](mitcad/edit-03.png) | 2892.6116219608143 / 2892.612 | PASS |
| fillet_radius_mm = 0.2 mm · [picture](mitcad/edit-04.png) | 2891.2259827025796 / 2891.226 | PASS |

All local probe coordinates and expected values are in result.json.
