# printer-compensation

Check lower/upper compensation bounds and one-sided height.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/blob/912e46662046f0413c5a951251a4fc89e9fc38a9/api/component/compensation.yml

```python
"""A ring corrected for printer error, with editable nominal dimensions."""
from cbf import Anchor, Compensation, Cylinder, Parameter, grow, shrink

outer = Parameter(20)
inner = Parameter(10)
height = Parameter(10)
printer = Compensation(0.1, relative=0.005, minimum=0.15, maximum=0.3)
stock = Cylinder(d=shrink(outer, printer), h=shrink(height, printer, sides=1),
                 anchor=Anchor.BOTTOM)
model = stock - Cylinder(d=grow(inner, printer), h=40)
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 2151.1973228648953,
    "bounds": [
      [
        -9.8,
        -9.8,
        0
      ],
      [
        9.8,
        9.8,
        9.85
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
        "volume": 2151.197322864895,
        "bounds": [
          [
            -9.8,
            -9.800000000000002,
            0.0
          ],
          [
            9.800000000000002,
            9.800000000000002,
            9.850000000000001
          ]
        ]
      }
    ],
    "volume": 2151.197322864895,
    "bounds": [
      [
        -9.8,
        -9.800000000000002,
        0.0
      ],
      [
        9.800000000000002,
        9.800000000000002,
        9.850000000000001
      ]
    ]
  },
  "step_volume": 2151.1973228648967,
  "step_fixed_volume": 2151.1973228648967,
  "step_integration_error": 5.651964448526028e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 2151.197322864895 / 2151.197 | PASS |
| outer = 50 mm · [picture](solidcraft/edit-01.png) | 18058.31400310655 / 18058.314 | PASS |
| inner = 30 mm · [picture](solidcraft/edit-02.png) | 11682.470562201983 / 11682.471 | PASS |
| inner = 8 mm · [picture](solidcraft/edit-03.png) | 18346.099598138637 / 18346.100 | PASS |
| height = 12 mm · [picture](solidcraft/edit-04.png) | 22052.570481417417 / 22052.570 | PASS |
| height = 6 mm · [picture](solidcraft/edit-05.png) | 10895.906867930054 / 10895.907 | PASS |
| outer = 20 mm · [picture](solidcraft/edit-06.png) | 1448.533001999734 / 1448.533 | PASS |
| inner = 10 mm · [picture](solidcraft/edit-07.png) | 1277.6146536811814 / 1277.615 | PASS |
| height = 10 mm · [picture](solidcraft/edit-08.png) | 2151.197322864895 / 2151.197 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 2151.1973228648953,
    "bounds": [
      [
        -9.8,
        -9.8,
        0
      ],
      [
        9.8,
        9.8,
        9.85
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
        "volume": 2151.197322864896,
        "bounds": [
          [
            -9.8,
            -9.8,
            0.0
          ],
          [
            9.8,
            9.8,
            9.850000000000001
          ]
        ]
      }
    ],
    "volume": 2151.197322864896,
    "bounds": [
      [
        -9.8,
        -9.8,
        0.0
      ],
      [
        9.8,
        9.8,
        9.850000000000001
      ]
    ]
  },
  "step_volume": 2151.1973228648953,
  "step_fixed_volume": 2151.197322864942,
  "step_integration_error": 2.8259822242630153e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 2151.197322864896 / 2151.197 | PASS |
| outer = 50 mm · [picture](mitcad/edit-01.png) | 18058.314003106538 / 18058.314 | PASS |
| inner = 30 mm · [picture](mitcad/edit-02.png) | 11682.470562201976 / 11682.471 | PASS |
| inner = 8 mm · [picture](mitcad/edit-03.png) | 18346.099598138644 / 18346.100 | PASS |
| height = 12 mm · [picture](mitcad/edit-04.png) | 22052.570481417413 / 22052.570 | PASS |
| height = 6 mm · [picture](mitcad/edit-05.png) | 10895.906867930062 / 10895.907 | PASS |
| outer = 20 mm · [picture](mitcad/edit-06.png) | 1448.5330019997339 / 1448.533 | PASS |
| inner = 10 mm · [picture](mitcad/edit-07.png) | 1277.614653681182 / 1277.615 | PASS |
| height = 10 mm · [picture](mitcad/edit-08.png) | 2151.197322864896 / 2151.197 | PASS |

All local probe coordinates and expected values are in result.json.
