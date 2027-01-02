# circular-sketch-eight

All hole centers must follow the edited pattern radius.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/issues/80

```python
from cbf import Circle, Circular, Cylinder, Parameter, Sketch

a = Parameter(20)
disc = Cylinder(d=100, h=5)
with Sketch(disc.top) as drill:
    Circle(d=6).at(x=a).pattern(Circular(8))

model = disc - drill.extrude(-5)
```

## solidcraft: FAIL

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 38138.93481458009,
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
        "volume": 38138.934814580076,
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
    "volume": 38138.934814580076,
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
  "step_volume": 38138.93481458011,
  "step_fixed_volume": 38138.93481458011,
  "step_integration_error": 3.769546289141946e-16,
  "problem": "a=35 mm: 8 incorrect local material probes: [{'point': (-20.0, 2.4492935982947065e-15, 0), 'expected': True, 'actual': False}, {'point': (24.748737341529164, 24.74873734152916, 0), 'expected': False, 'actual': True}, {'point': (2.1431318985078682e-15, 35.0, 0), 'expected': False, 'actual': True}, {'point': (-24.74873734152916, 24.748737341529164, 0), 'expected': False, 'actual': True}, {'point': (-35.0, 4.2862637970157365e-15, 0), 'expected': False, 'actual': True}, {'point': (-24.748737341529168, -24.74873734152916, 0), 'expected': False, 'actual': True}, {'point': (-6.429395695523604e-15, -35.0, 0), 'expected': False, 'actual': True}, {'point': (24.748737341529157, -24.748737341529168, 0), 'expected': False, 'actual': True}]\na=12 mm: 6 incorrect local material probes: [{'point': (7.347880794884119e-16, 12.0, 0), 'expected': False, 'actual': True}, {'point': (-8.48528137423857, 8.485281374238571, 0), 'expected': False, 'actual': True}, {'point': (-12.0, 1.4695761589768238e-15, 0), 'expected': False, 'actual': True}, {'point': (-8.485281374238571, -8.48528137423857, 0), 'expected': False, 'actual': True}, {'point': (-2.204364238465236e-15, -12.0, 0), 'expected': False, 'actual': True}, {'point': (-20.0, 2.4492935982947065e-15, 0), 'expected': True, 'actual': False}]\na=27 mm: 8 incorrect local material probes: [{'point': (-14.14213562373095, 14.142135623730951, 0), 'expected': True, 'actual': False}, {'point': (-20.0, 2.4492935982947065e-15, 0), 'expected': True, 'actual': False}, {'point': (-14.142135623730955, -14.14213562373095, 0), 'expected': True, 'actual': False}, {'point': (1.6532731788489269e-15, 27.0, 0), 'expected': False, 'actual': True}, {'point': (-19.09188309203678, 19.091883092036785, 0), 'expected': False, 'actual': True}, {'point': (-27.0, 3.3065463576978537e-15, 0), 'expected': False, 'actual': True}, {'point': (-19.091883092036788, -19.09188309203678, 0), 'expected': False, 'actual': True}, {'point': (-4.95981953654678e-15, -27.0, 0), 'expected': False, 'actual': True}]",
  "assertions": [
    "ASSERT FAILED: a=35 mm: 8 incorrect local material probes: [{'point': (-20.0, 2.4492935982947065e-15, 0), 'expected': True, 'actual': False}, {'point': (24.748737341529164, 24.74873734152916, 0), 'expected': False, 'actual': True}, {'point': (2.1431318985078682e-15, 35.0, 0), 'expected': False, 'actual': True}, {'point': (-24.74873734152916, 24.748737341529164, 0), 'expected': False, 'actual': True}, {'point': (-35.0, 4.2862637970157365e-15, 0), 'expected': False, 'actual': True}, {'point': (-24.748737341529168, -24.74873734152916, 0), 'expected': False, 'actual': True}, {'point': (-6.429395695523604e-15, -35.0, 0), 'expected': False, 'actual': True}, {'point': (24.748737341529157, -24.748737341529168, 0), 'expected': False, 'actual': True}]\na=12 mm: 6 incorrect local material probes: [{'point': (7.347880794884119e-16, 12.0, 0), 'expected': False, 'actual': True}, {'point': (-8.48528137423857, 8.485281374238571, 0), 'expected': False, 'actual': True}, {'point': (-12.0, 1.4695761589768238e-15, 0), 'expected': False, 'actual': True}, {'point': (-8.485281374238571, -8.48528137423857, 0), 'expected': False, 'actual': True}, {'point': (-2.204364238465236e-15, -12.0, 0), 'expected': False, 'actual': True}, {'point': (-20.0, 2.4492935982947065e-15, 0), 'expected': True, 'actual': False}]\na=27 mm: 8 incorrect local material probes: [{'point': (-14.14213562373095, 14.142135623730951, 0), 'expected': True, 'actual': False}, {'point': (-20.0, 2.4492935982947065e-15, 0), 'expected': True, 'actual': False}, {'point': (-14.142135623730955, -14.14213562373095, 0), 'expected': True, 'actual': False}, {'point': (1.6532731788489269e-15, 27.0, 0), 'expected': False, 'actual': True}, {'point': (-19.09188309203678, 19.091883092036785, 0), 'expected': False, 'actual': True}, {'point': (-27.0, 3.3065463576978537e-15, 0), 'expected': False, 'actual': True}, {'point': (-19.091883092036788, -19.09188309203678, 0), 'expected': False, 'actual': True}, {'point': (-4.95981953654678e-15, -27.0, 0), 'expected': False, 'actual': True}]"
  ]
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 38138.934814580076 / 38138.935 | PASS |
| a = 35 mm · [picture](solidcraft/edit-01.png) | 38138.934814580076 / 38138.935 | 8 incorrect local material probes: [{'point': (-20.0, 2.4492935982947065e-15, 0), 'expected': True, 'actual': False}, {'point': (24.748737341529164, 24.74873734152916, 0), 'expected': False, 'actual': True}, {'point': (2.1431318985078682e-15, 35.0, 0), 'expected': False, 'actual': True}, {'point': (-24.74873734152916, 24.748737341529164, 0), 'expected': False, 'actual': True}, {'point': (-35.0, 4.2862637970157365e-15, 0), 'expected': False, 'actual': True}, {'point': (-24.748737341529168, -24.74873734152916, 0), 'expected': False, 'actual': True}, {'point': (-6.429395695523604e-15, -35.0, 0), 'expected': False, 'actual': True}, {'point': (24.748737341529157, -24.748737341529168, 0), 'expected': False, 'actual': True}] |
| a = 12 mm · [picture](solidcraft/edit-02.png) | 38138.934814580076 / 38138.935 | 6 incorrect local material probes: [{'point': (7.347880794884119e-16, 12.0, 0), 'expected': False, 'actual': True}, {'point': (-8.48528137423857, 8.485281374238571, 0), 'expected': False, 'actual': True}, {'point': (-12.0, 1.4695761589768238e-15, 0), 'expected': False, 'actual': True}, {'point': (-8.485281374238571, -8.48528137423857, 0), 'expected': False, 'actual': True}, {'point': (-2.204364238465236e-15, -12.0, 0), 'expected': False, 'actual': True}, {'point': (-20.0, 2.4492935982947065e-15, 0), 'expected': True, 'actual': False}] |
| a = 27 mm · [picture](solidcraft/edit-03.png) | 38138.934814580076 / 38138.935 | 8 incorrect local material probes: [{'point': (-14.14213562373095, 14.142135623730951, 0), 'expected': True, 'actual': False}, {'point': (-20.0, 2.4492935982947065e-15, 0), 'expected': True, 'actual': False}, {'point': (-14.142135623730955, -14.14213562373095, 0), 'expected': True, 'actual': False}, {'point': (1.6532731788489269e-15, 27.0, 0), 'expected': False, 'actual': True}, {'point': (-19.09188309203678, 19.091883092036785, 0), 'expected': False, 'actual': True}, {'point': (-27.0, 3.3065463576978537e-15, 0), 'expected': False, 'actual': True}, {'point': (-19.091883092036788, -19.09188309203678, 0), 'expected': False, 'actual': True}, {'point': (-4.95981953654678e-15, -27.0, 0), 'expected': False, 'actual': True}] |
| a = 20 mm · [picture](solidcraft/edit-04.png) | 38138.934814580076 / 38138.935 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 38138.93481458009,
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
        "volume": 38138.93481458008,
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
    "volume": 38138.93481458008,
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
  "step_volume": 38138.9348145801,
  "step_fixed_volume": 38138.934814581604,
  "step_integration_error": 3.769546289141947e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 38138.93481458008 / 38138.935 | PASS |
| a = 35 mm · [picture](mitcad/edit-01.png) | 38138.9348145801 / 38138.935 | PASS |
| a = 12 mm · [picture](mitcad/edit-02.png) | 38138.93481458008 / 38138.935 | PASS |
| a = 27 mm · [picture](mitcad/edit-03.png) | 38138.93481458013 / 38138.935 | PASS |
| a = 20 mm · [picture](mitcad/edit-04.png) | 38138.93481458008 / 38138.935 | PASS |

All local probe coordinates and expected values are in result.json.
