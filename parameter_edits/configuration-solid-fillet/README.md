# configuration-solid-fillet

Switch Medium and Small repeatedly in the same design; every corner must return.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/issues/58

```python
from cbf import Configuration, Configurations, Edges, Outline, Parameter, Plane, Sketch, cadmath

size = Parameter(80)
wall = Parameter(4)
x, z, half = 12.88 + wall, 10.24 + wall, size / 2
with Sketch(Plane.XZ) as drawing:
    (
        Outline(0, 0)
        .line_to(0, half)
        .line_to(x, half, name="end")
        .line_to(x, z, name="side")
        .line_to(half, z, name="top")
        .line_to(half, 0, name="tip")
        .close()
    )

part = drawing.extrude(9)
part = part.fillet(6, Edges.between(part.face("end"), part.face("side")))
part = part.fillet(6, Edges.between(part.face("top"), part.face("tip")))
part = part.fillet(cadmath.min(10, half-x-6.25), Edges.between(part.face("side"), part.face("top")))
model = Configurations(
    part,
    Configuration("Medium"),
    Configuration("Small", size=60, wall=2),
)
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 9093.938862823843,
    "bounds": [
      [
        0,
        -9,
        0
      ],
      [
        40.0,
        0,
        40.0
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
        "volume": 9093.938862823843,
        "bounds": [
          [
            0.0,
            -9.0,
            0.0
          ],
          [
            40.0,
            0.0,
            40.0
          ]
        ]
      }
    ],
    "volume": 9093.938862823843,
    "bounds": [
      [
        0.0,
        -9.0,
        0.0
      ],
      [
        40.0,
        0.0,
        40.0
      ]
    ]
  },
  "step_volume": 9093.938862823843,
  "step_fixed_volume": 9093.938862823843,
  "step_integration_error": 3.750415725347666e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 9093.938862823843 / 9093.939 | PASS |
| configuration = Small · [picture](solidcraft/edit-01.png) | 5696.1150750253055 / 5696.115 | PASS |
| configuration = Medium · [picture](solidcraft/edit-02.png) | 9093.938862823843 / 9093.939 | PASS |
| configuration = Small · [picture](solidcraft/edit-03.png) | 5696.1150750253055 / 5696.115 | PASS |
| configuration = Medium · [picture](solidcraft/edit-04.png) | 9093.938862823843 / 9093.939 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 9093.938862823843,
    "bounds": [
      [
        0,
        -9,
        0
      ],
      [
        40.0,
        0,
        40.0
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
        "volume": 9093.938862823843,
        "bounds": [
          [
            0.0,
            -9.0,
            0.0
          ],
          [
            40.0,
            0.0,
            40.0
          ]
        ]
      }
    ],
    "volume": 9093.938862823843,
    "bounds": [
      [
        0.0,
        -9.0,
        0.0
      ],
      [
        40.0,
        0.0,
        40.0
      ]
    ]
  },
  "step_volume": 9093.938862823905,
  "step_fixed_volume": 9093.938862823907,
  "step_integration_error": 2.492879684604394e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 9093.938862823843 / 9093.939 | PASS |
| configuration = Small · [picture](mitcad/edit-01.png) | 5696.115075025304 / 5696.115 | PASS |
| configuration = Medium · [picture](mitcad/edit-02.png) | 9093.938862823843 / 9093.939 | PASS |
| configuration = Small · [picture](mitcad/edit-03.png) | 5696.115075025304 / 5696.115 | PASS |
| configuration = Medium · [picture](mitcad/edit-04.png) | 9093.938862823843 / 9093.939 | PASS |

All local probe coordinates and expected values are in result.json.
