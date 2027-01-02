# circular-sketch-six

All hole centers must follow the edited pattern radius.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/issues/80

```python
from cbf import Circle, Circular, Cylinder, Parameter, Sketch

a = Parameter(20)
disc = Cylinder(d=100, h=5)
with Sketch(disc.top) as drill:
    Circle(d=8).at(x=a).pattern(Circular(6))

model = disc - drill.extrude(-5)
```

## solidcraft: FAIL

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 37761.94369614931,
    "bounds": [
      [
        -50,
        -50,
        -2.5
      ],
      [
        50,
        50,
        2.5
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
        "volume": 37761.94369614932,
        "bounds": [
          [
            -49.99999999999999,
            -50.0,
            -2.5000000000000004
          ],
          [
            50.0,
            50.0,
            2.5000000000000004
          ]
        ]
      }
    ],
    "volume": 37761.94369614932,
    "bounds": [
      [
        -49.99999999999999,
        -50.0,
        -2.5000000000000004
      ],
      [
        50.0,
        50.0,
        2.5000000000000004
      ]
    ]
  },
  "step_volume": 37761.943696149334,
  "step_fixed_volume": 37761.943696149334,
  "step_integration_error": 1.0601848938211733e-15,
  "problem": "a=35 mm: 6 incorrect local material probes: [{'point': (-20.0, 2.4492935982947065e-15, 0), 'expected': True, 'actual': False}, {'point': (17.500000000000004, 30.31088913245535, 0), 'expected': False, 'actual': True}, {'point': (-17.499999999999993, 30.310889132455355, 0), 'expected': False, 'actual': True}, {'point': (-35.0, 4.2862637970157365e-15, 0), 'expected': False, 'actual': True}, {'point': (-17.500000000000014, -30.310889132455344, 0), 'expected': False, 'actual': True}, {'point': (17.500000000000004, -30.31088913245535, 0), 'expected': False, 'actual': True}]\na=12 mm: 4 incorrect local material probes: [{'point': (-5.999999999999997, 10.392304845413264, 0), 'expected': False, 'actual': True}, {'point': (-12.0, 1.4695761589768238e-15, 0), 'expected': False, 'actual': True}, {'point': (-6.000000000000005, -10.39230484541326, 0), 'expected': False, 'actual': True}, {'point': (-20.0, 2.4492935982947065e-15, 0), 'expected': True, 'actual': False}]\na=27 mm: 6 incorrect local material probes: [{'point': (-9.999999999999996, 17.320508075688775, 0), 'expected': True, 'actual': False}, {'point': (-20.0, 2.4492935982947065e-15, 0), 'expected': True, 'actual': False}, {'point': (-10.000000000000009, -17.320508075688767, 0), 'expected': True, 'actual': False}, {'point': (-13.499999999999995, 23.382685902179844, 0), 'expected': False, 'actual': True}, {'point': (-27.0, 3.3065463576978537e-15, 0), 'expected': False, 'actual': True}, {'point': (-13.500000000000012, -23.382685902179837, 0), 'expected': False, 'actual': True}]",
  "assertions": [
    "ASSERT FAILED: a=35 mm: 6 incorrect local material probes: [{'point': (-20.0, 2.4492935982947065e-15, 0), 'expected': True, 'actual': False}, {'point': (17.500000000000004, 30.31088913245535, 0), 'expected': False, 'actual': True}, {'point': (-17.499999999999993, 30.310889132455355, 0), 'expected': False, 'actual': True}, {'point': (-35.0, 4.2862637970157365e-15, 0), 'expected': False, 'actual': True}, {'point': (-17.500000000000014, -30.310889132455344, 0), 'expected': False, 'actual': True}, {'point': (17.500000000000004, -30.31088913245535, 0), 'expected': False, 'actual': True}]\na=12 mm: 4 incorrect local material probes: [{'point': (-5.999999999999997, 10.392304845413264, 0), 'expected': False, 'actual': True}, {'point': (-12.0, 1.4695761589768238e-15, 0), 'expected': False, 'actual': True}, {'point': (-6.000000000000005, -10.39230484541326, 0), 'expected': False, 'actual': True}, {'point': (-20.0, 2.4492935982947065e-15, 0), 'expected': True, 'actual': False}]\na=27 mm: 6 incorrect local material probes: [{'point': (-9.999999999999996, 17.320508075688775, 0), 'expected': True, 'actual': False}, {'point': (-20.0, 2.4492935982947065e-15, 0), 'expected': True, 'actual': False}, {'point': (-10.000000000000009, -17.320508075688767, 0), 'expected': True, 'actual': False}, {'point': (-13.499999999999995, 23.382685902179844, 0), 'expected': False, 'actual': True}, {'point': (-27.0, 3.3065463576978537e-15, 0), 'expected': False, 'actual': True}, {'point': (-13.500000000000012, -23.382685902179837, 0), 'expected': False, 'actual': True}]"
  ]
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 37761.94369614932 / 37761.944 | PASS |
| a = 35 mm · [picture](solidcraft/edit-01.png) | 37761.943696149334 / 37761.944 | 6 incorrect local material probes: [{'point': (-20.0, 2.4492935982947065e-15, 0), 'expected': True, 'actual': False}, {'point': (17.500000000000004, 30.31088913245535, 0), 'expected': False, 'actual': True}, {'point': (-17.499999999999993, 30.310889132455355, 0), 'expected': False, 'actual': True}, {'point': (-35.0, 4.2862637970157365e-15, 0), 'expected': False, 'actual': True}, {'point': (-17.500000000000014, -30.310889132455344, 0), 'expected': False, 'actual': True}, {'point': (17.500000000000004, -30.31088913245535, 0), 'expected': False, 'actual': True}] |
| a = 12 mm · [picture](solidcraft/edit-02.png) | 37761.94369614932 / 37761.944 | 4 incorrect local material probes: [{'point': (-5.999999999999997, 10.392304845413264, 0), 'expected': False, 'actual': True}, {'point': (-12.0, 1.4695761589768238e-15, 0), 'expected': False, 'actual': True}, {'point': (-6.000000000000005, -10.39230484541326, 0), 'expected': False, 'actual': True}, {'point': (-20.0, 2.4492935982947065e-15, 0), 'expected': True, 'actual': False}] |
| a = 27 mm · [picture](solidcraft/edit-03.png) | 37761.94369614932 / 37761.944 | 6 incorrect local material probes: [{'point': (-9.999999999999996, 17.320508075688775, 0), 'expected': True, 'actual': False}, {'point': (-20.0, 2.4492935982947065e-15, 0), 'expected': True, 'actual': False}, {'point': (-10.000000000000009, -17.320508075688767, 0), 'expected': True, 'actual': False}, {'point': (-13.499999999999995, 23.382685902179844, 0), 'expected': False, 'actual': True}, {'point': (-27.0, 3.3065463576978537e-15, 0), 'expected': False, 'actual': True}, {'point': (-13.500000000000012, -23.382685902179837, 0), 'expected': False, 'actual': True}] |
| a = 20 mm · [picture](solidcraft/edit-04.png) | 37761.94369614932 / 37761.944 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 37761.94369614931,
    "bounds": [
      [
        -50,
        -50,
        -2.5
      ],
      [
        50,
        50,
        2.5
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
        "volume": 37761.94369614933,
        "bounds": [
          [
            -50.0,
            -50.0,
            -2.5
          ],
          [
            50.0,
            50.0,
            2.5
          ]
        ]
      }
    ],
    "volume": 37761.94369614933,
    "bounds": [
      [
        -50.0,
        -50.0,
        -2.5
      ],
      [
        50.0,
        50.0,
        2.5
      ]
    ]
  },
  "step_volume": 37761.94369614933,
  "step_fixed_volume": 37761.94369615078,
  "step_integration_error": 4.2407395752846825e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 37761.94369614933 / 37761.944 | PASS |
| a = 35 mm · [picture](mitcad/edit-01.png) | 37761.94369614936 / 37761.944 | PASS |
| a = 12 mm · [picture](mitcad/edit-02.png) | 37761.94369614933 / 37761.944 | PASS |
| a = 27 mm · [picture](mitcad/edit-03.png) | 37761.94369614931 / 37761.944 | PASS |
| a = 20 mm · [picture](mitcad/edit-04.png) | 37761.94369614933 / 37761.944 | PASS |

All local probe coordinates and expected values are in result.json.
