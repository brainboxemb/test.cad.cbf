# rectangle-radius-rotated

Change only the corner radius; the stock dimensions must stay fixed.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/issues/57

```python
from cbf import Parameter, Plane, Rectangle, Sketch

r = Parameter(10)
with Sketch(Plane.XY) as drawing:
    Rectangle(80, 40, radius=r).rotate(30)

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
        -40.98076211353316,
        -33.66025403784438,
        0
      ],
      [
        40.98076211353316,
        33.66025403784438,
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
        "volume": 31141.592653565487,
        "bounds": [
          [
            -40.980762113514814,
            -33.66025403783482,
            0.0
          ],
          [
            40.980762113514814,
            33.66025403783481,
            10.000000000000002
          ]
        ]
      }
    ],
    "volume": 31141.592653565487,
    "bounds": [
      [
        -40.980762113514814,
        -33.66025403783482,
        0.0
      ],
      [
        40.980762113514814,
        33.66025403783481,
        10.000000000000002
      ]
    ]
  },
  "step_volume": 31141.592653565487,
  "step_fixed_volume": 31141.592653565487,
  "step_integration_error": 2.8421709430429207e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 31141.592653565487 / 31141.593 | PASS |
| r = 5 mm · [picture](solidcraft/edit-01.png) | 31785.398163373156 / 31785.398 | PASS |
| r = 15 mm · [picture](solidcraft/edit-02.png) | 30068.583470552934 / 30068.583 | PASS |
| r = 10 mm · [picture](solidcraft/edit-03.png) | 31141.592653565487 / 31141.593 | PASS |
| r = 19 mm · [picture](solidcraft/edit-04.png) | 28901.14947943506 / 28901.149 | PASS |
| r = 1 mm · [picture](solidcraft/edit-05.png) | 31991.41592651183 / 31991.416 | PASS |
| r = 10 mm · [picture](solidcraft/edit-06.png) | 31141.592653565487 / 31141.593 | PASS |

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
        -40.98076211353316,
        -33.66025403784438,
        0
      ],
      [
        40.98076211353316,
        33.66025403784438,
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
        "volume": 31141.59265356548,
        "bounds": [
          [
            -40.98076211351481,
            -33.66025403783481,
            0.0
          ],
          [
            40.98076211351481,
            33.66025403783481,
            10.0
          ]
        ]
      }
    ],
    "volume": 31141.59265356548,
    "bounds": [
      [
        -40.98076211351481,
        -33.66025403783481,
        0.0
      ],
      [
        40.98076211351481,
        33.66025403783481,
        10.0
      ]
    ]
  },
  "step_volume": 31141.592653560605,
  "step_fixed_volume": 31141.592653559772,
  "step_integration_error": 4.971022424504646e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 31141.59265356548 / 31141.593 | PASS |
| r = 5 mm · [picture](mitcad/edit-01.png) | 31785.398163373127 / 31785.398 | PASS |
| r = 15 mm · [picture](mitcad/edit-02.png) | 30068.583470552716 / 30068.583 | PASS |
| r = 10 mm · [picture](mitcad/edit-03.png) | 31141.59265356548 / 31141.593 | PASS |
| r = 19 mm · [picture](mitcad/edit-04.png) | 28901.149479434833 / 28901.149 | PASS |
| r = 1 mm · [picture](mitcad/edit-05.png) | 31991.415926511578 / 31991.416 | PASS |
| r = 10 mm · [picture](mitcad/edit-06.png) | 31141.59265356548 / 31141.593 | PASS |

All local probe coordinates and expected values are in result.json.
