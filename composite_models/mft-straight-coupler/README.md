# mft-straight-coupler

Edit the rail wall thickness while preserving the print-ready arc-and-roof holes.

Source: https://github.com/brainboxemb/catalog.cad.cbpf/tree/main/models/assemblies/simple_mft_assembly

```python
"""Rail seam support with a beveled section and self-supporting hole roofs."""
from cbf import Outline, Parameter, Plane, Sketch

wall = Parameter(5)
with Sketch(Plane.XZ) as section:
    (
        Outline(-17, 0).line_to(wall - 1, 0).line_to(wall, 1)
        .line_to(wall, 32).line_to(wall - 1, 33).line_to(0, 33)
        .line_to(0, 6).line_to(-17, 6).line_to(-18, 5)
        .line_to(-18, 1).close()
    )

support = section.extrude(110, centered=True)

with Sketch(Plane.YZ) as holes:
    for station, radius in ((-47, 4.25), (47, 4.25), (-22, 3.3), (22, 3.3)):
        tangent = radius / 2**0.5
        (
            Outline(station - tangent, 19.5 + tangent)
            .arc_to(station + tangent, 19.5 + tangent,
                    through=(station, 19.5 - radius))
            .line_to(station, 19.5 + 2*tangent).close()
        )

model = support - holes.extrude(wall)
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 28838.29779022706,
    "bounds": [
      [
        -18,
        -55,
        0
      ],
      [
        5,
        55,
        33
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
        "volume": 28838.297790226974,
        "bounds": [
          [
            -18.0,
            -55.0,
            0.0
          ],
          [
            5.0,
            55.0,
            33.0
          ]
        ]
      }
    ],
    "volume": 28838.297790226974,
    "bounds": [
      [
        -18.0,
        -55.0,
        0.0
      ],
      [
        5.0,
        55.0,
        33.0
      ]
    ]
  },
  "step_volume": 28838.29779022697,
  "step_fixed_volume": 28838.297790226963,
  "step_integration_error": 3.647415389469653e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 28838.297790226974 / 28838.298 | PASS |
| wall = 7 mm · [picture](solidcraft/edit-01.png) | 35709.616906317766 / 35709.617 | PASS |
| wall = 3 mm · [picture](solidcraft/edit-02.png) | 21966.978674136186 / 21966.979 | PASS |
| wall = 5 mm · [picture](solidcraft/edit-03.png) | 28838.297790226974 / 28838.298 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 28838.29779022706,
    "bounds": [
      [
        -18,
        -55,
        0
      ],
      [
        5,
        55,
        33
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
        "volume": 28838.29779022703,
        "bounds": [
          [
            -18.0,
            -55.0,
            0.0
          ],
          [
            5.0,
            55.0,
            33.0
          ]
        ]
      }
    ],
    "volume": 28838.29779022703,
    "bounds": [
      [
        -18.0,
        -55.0,
        0.0
      ],
      [
        5.0,
        55.0,
        33.0
      ]
    ]
  },
  "step_volume": 28838.297790227105,
  "step_fixed_volume": 28838.29779022711,
  "step_integration_error": 3.6474153894711963e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 28838.29779022703 / 28838.298 | PASS |
| wall = 7 mm · [picture](mitcad/edit-01.png) | 35709.61690631783 / 35709.617 | PASS |
| wall = 3 mm · [picture](mitcad/edit-02.png) | 21966.978674136248 / 21966.979 | PASS |
| wall = 5 mm · [picture](mitcad/edit-03.png) | 28838.29779022703 / 28838.298 | PASS |

All local probe coordinates and expected values are in result.json.
