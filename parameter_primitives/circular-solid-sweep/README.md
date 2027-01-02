# circular-solid-sweep

The three bores follow the sweep angle rather than merely retaining volume.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/issues/83

```python
from cbf import Box, Circular, Cylinder, Parameter, Type

sweep = Parameter(120, Type.ANGLE)
plate = Box(100, 100, 10)
seed = Cylinder(d=6, h=20).move(x=25)
model = plate - seed.pattern(Circular(3, angle=sweep))
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 99151.76998353076,
    "bounds": [
      [
        -50,
        -50,
        -5
      ],
      [
        50,
        50,
        5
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
        "volume": 99151.76998353074,
        "bounds": [
          [
            -50.0,
            -50.0,
            -5.0
          ],
          [
            50.0,
            50.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 99151.76998353074,
    "bounds": [
      [
        -50.0,
        -50.0,
        -5.0
      ],
      [
        50.0,
        50.0,
        5.0
      ]
    ]
  },
  "step_volume": 99151.76998353077,
  "step_fixed_volume": 99151.76998353077,
  "step_integration_error": 5.654319433712937e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 99151.76998353074 / 99151.770 | PASS |
| sweep = 180 deg · [picture](solidcraft/edit-01.png) | 99151.76998353074 / 99151.770 | PASS |
| sweep = 60 deg · [picture](solidcraft/edit-02.png) | 99151.76998353074 / 99151.770 | PASS |
| sweep = 120 deg · [picture](solidcraft/edit-03.png) | 99151.76998353074 / 99151.770 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 99151.76998353076,
    "bounds": [
      [
        -50,
        -50,
        -5
      ],
      [
        50,
        50,
        5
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
        "volume": 99151.76998353073,
        "bounds": [
          [
            -50.0,
            -50.0,
            -5.0
          ],
          [
            50.0,
            50.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 99151.76998353073,
    "bounds": [
      [
        -50.0,
        -50.0,
        -5.0
      ],
      [
        50.0,
        50.0,
        5.0
      ]
    ]
  },
  "step_volume": 99151.76998353077,
  "step_fixed_volume": 99151.76998353047,
  "step_integration_error": 5.654319433712929e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 99151.76998353073 / 99151.770 | PASS |
| sweep = 180 deg · [picture](mitcad/edit-01.png) | 99151.76998353068 / 99151.770 | PASS |
| sweep = 60 deg · [picture](mitcad/edit-02.png) | 99151.7699835307 / 99151.770 | PASS |
| sweep = 120 deg · [picture](mitcad/edit-03.png) | 99151.76998353073 / 99151.770 | PASS |

All local probe coordinates and expected values are in result.json.
