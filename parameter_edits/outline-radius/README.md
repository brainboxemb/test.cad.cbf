# outline-radius

Change only the corner radius; the stock dimensions must stay fixed.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/issues/57

```python
from cbf import Outline, Parameter, Plane, Sketch

r = Parameter(10)
with Sketch(Plane.XY) as drawing:
    (
        Outline(-40, -20)
        .line_to(40, -20, radius=r)
        .line_to(40, 20, radius=r)
        .line_to(-40, 20, radius=r)
        .close(radius=r)
    )

model = drawing.extrude(10)
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 31141.592653589792,
    "bounds": [
      [
        -40.0,
        -20.0,
        0
      ],
      [
        40.0,
        20.0,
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
        "volume": 31141.59265358979,
        "bounds": [
          [
            -40.0,
            -20.0,
            0.0
          ],
          [
            40.0,
            20.0,
            10.0
          ]
        ]
      }
    ],
    "volume": 31141.59265358979,
    "bounds": [
      [
        -40.0,
        -20.0,
        0.0
      ],
      [
        40.0,
        20.0,
        10.0
      ]
    ]
  },
  "step_volume": 31141.592653589796,
  "step_fixed_volume": 31141.592653589792,
  "step_integration_error": 2.1316282072803e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 31141.59265358979 / 31141.593 | PASS |
| r = 5 mm · [picture](solidcraft/edit-01.png) | 31785.398163397447 / 31785.398 | PASS |
| r = 15 mm · [picture](solidcraft/edit-02.png) | 30068.583470577032 / 30068.583 | PASS |
| r = 10 mm · [picture](solidcraft/edit-03.png) | 31141.59265358979 / 31141.593 | PASS |
| r = 19 mm · [picture](solidcraft/edit-04.png) | 28901.149479459156 / 28901.149 | PASS |
| r = 1 mm · [picture](solidcraft/edit-05.png) | 31991.415926535898 / 31991.416 | PASS |
| r = 10 mm · [picture](solidcraft/edit-06.png) | 31141.59265358979 / 31141.593 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 31141.592653589792,
    "bounds": [
      [
        -40.0,
        -20.0,
        0
      ],
      [
        40.0,
        20.0,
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
        "volume": 31141.592653589792,
        "bounds": [
          [
            -40.0,
            -20.0,
            0.0
          ],
          [
            40.0,
            20.0,
            10.0
          ]
        ]
      }
    ],
    "volume": 31141.592653589792,
    "bounds": [
      [
        -40.0,
        -20.0,
        0.0
      ],
      [
        40.0,
        20.0,
        10.0
      ]
    ]
  },
  "step_volume": 31141.592653589796,
  "step_fixed_volume": 31141.59265359034,
  "step_integration_error": 2.1316282072803e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 31141.592653589792 / 31141.593 | PASS |
| r = 5 mm · [picture](mitcad/edit-01.png) | 31785.398163397454 / 31785.398 | PASS |
| r = 15 mm · [picture](mitcad/edit-02.png) | 30068.58347057704 / 30068.583 | PASS |
| r = 10 mm · [picture](mitcad/edit-03.png) | 31141.592653589792 / 31141.593 | PASS |
| r = 19 mm · [picture](mitcad/edit-04.png) | 28901.14947945915 / 28901.149 | PASS |
| r = 1 mm · [picture](mitcad/edit-05.png) | 31991.4159265359 / 31991.416 | PASS |
| r = 10 mm · [picture](mitcad/edit-06.png) | 31141.592653589792 / 31141.593 | PASS |

All local probe coordinates and expected values are in result.json.
