# ellipse-minor-crosses

The vertical axis grows past the horizontal axis and back.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/issues/81

```python
from cbf import Ellipse, Parameter, Plane, Sketch

b = Parameter(20)
with Sketch(Plane.XY) as drawing:
    Ellipse(40, b)

model = drawing.extrude(5)
```

## solidcraft: FAIL

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 3141.5926535897934,
    "bounds": [
      [
        -20.0,
        -10.0,
        0
      ],
      [
        20.0,
        10.0,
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
        "volume": 3141.5926535897925,
        "bounds": [
          [
            -20.0,
            -10.0,
            0.0
          ],
          [
            20.0,
            10.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 3141.5926535897925,
    "bounds": [
      [
        -20.0,
        -10.0,
        0.0
      ],
      [
        20.0,
        10.0,
        5.0
      ]
    ]
  },
  "step_volume": 3141.592654080395,
  "step_fixed_volume": 3169.35847301618,
  "step_integration_error": 1.0422041580219652e-13,
  "problem": "b=60 mm: native volume: 6283.185307, expected 9424.777961; STEP volume: 6283.185307, expected 9424.777961; bounds: [[-19.999999999999886, -19.99999999999981, 0.0], [19.999999999999943, 20.000000000000018, 5.000000000000001]], expected ((-20.0, -30.0, 0), (20.0, 30.0, 5)); 4 incorrect local material probes: [{'point': (-9, -19, 2.5), 'expected': True, 'actual': False}, {'point': (-9, 19, 2.5), 'expected': True, 'actual': False}, {'point': (9, -19, 2.5), 'expected': True, 'actual': False}, {'point': (9, 19, 2.5), 'expected': True, 'actual': False}]",
  "assertions": [
    "ASSERT FAILED: b=60 mm: native volume: 6283.185307, expected 9424.777961; STEP volume: 6283.185307, expected 9424.777961; bounds: [[-19.999999999999886, -19.99999999999981, 0.0], [19.999999999999943, 20.000000000000018, 5.000000000000001]], expected ((-20.0, -30.0, 0), (20.0, 30.0, 5)); 4 incorrect local material probes: [{'point': (-9, -19, 2.5), 'expected': True, 'actual': False}, {'point': (-9, 19, 2.5), 'expected': True, 'actual': False}, {'point': (9, -19, 2.5), 'expected': True, 'actual': False}, {'point': (9, 19, 2.5), 'expected': True, 'actual': False}]"
  ]
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 3141.5926535897925 / 3141.593 | PASS |
| b = 30 mm · [picture](solidcraft/edit-01.png) | 4712.388980384631 / 4712.389 | PASS |
| b = 60 mm · [picture](solidcraft/edit-02.png) | 6283.185307179534 / 9424.778 | native volume: 6283.185307, expected 9424.777961; STEP volume: 6283.185307, expected 9424.777961; bounds: [[-19.999999999999886, -19.99999999999981, 0.0], [19.999999999999943, 20.000000000000018, 5.000000000000001]], expected ((-20.0, -30.0, 0), (20.0, 30.0, 5)); 4 incorrect local material probes: [{'point': (-9, -19, 2.5), 'expected': True, 'actual': False}, {'point': (-9, 19, 2.5), 'expected': True, 'actual': False}, {'point': (9, -19, 2.5), 'expected': True, 'actual': False}, {'point': (9, 19, 2.5), 'expected': True, 'actual': False}] |
| b = 40 mm · [picture](solidcraft/edit-03.png) | 6283.185307179534 / 6283.185 | PASS |
| b = 20 mm · [picture](solidcraft/edit-04.png) | 3141.5926535897925 / 3141.593 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: FAIL

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 3141.5926535897934,
    "bounds": [
      [
        -20.0,
        -10.0,
        0
      ],
      [
        20.0,
        10.0,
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
        "volume": 3141.592653589794,
        "bounds": [
          [
            -20.0,
            -10.0,
            0.0
          ],
          [
            20.0,
            10.0,
            5.0
          ]
        ]
      }
    ],
    "volume": 3141.592653589794,
    "bounds": [
      [
        -20.0,
        -10.0,
        0.0
      ],
      [
        20.0,
        10.0,
        5.0
      ]
    ]
  },
  "step_volume": 3141.592671008155,
  "step_fixed_volume": 3141.592653589793,
  "step_integration_error": 3.4106051316484834e-16,
  "problem": "b=60 mm: native volume: 6283.185307, expected 9424.777961; STEP volume: 6283.185342, expected 9424.777961; bounds: [[-20.0, -20.0, 0.0], [20.0, 20.0, 5.0]], expected ((-20.0, -30.0, 0), (20.0, 30.0, 5)); 4 incorrect local material probes: [{'point': (-9, -19, 2.5), 'expected': True, 'actual': False}, {'point': (-9, 19, 2.5), 'expected': True, 'actual': False}, {'point': (9, -19, 2.5), 'expected': True, 'actual': False}, {'point': (9, 19, 2.5), 'expected': True, 'actual': False}]",
  "assertions": [
    "ASSERT FAILED: b=60 mm: native volume: 6283.185307, expected 9424.777961; STEP volume: 6283.185342, expected 9424.777961; bounds: [[-20.0, -20.0, 0.0], [20.0, 20.0, 5.0]], expected ((-20.0, -30.0, 0), (20.0, 30.0, 5)); 4 incorrect local material probes: [{'point': (-9, -19, 2.5), 'expected': True, 'actual': False}, {'point': (-9, 19, 2.5), 'expected': True, 'actual': False}, {'point': (9, -19, 2.5), 'expected': True, 'actual': False}, {'point': (9, 19, 2.5), 'expected': True, 'actual': False}]"
  ]
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 3141.592653589794 / 3141.593 | PASS |
| b = 30 mm · [picture](mitcad/edit-01.png) | 4712.38898038469 / 4712.389 | PASS |
| b = 60 mm · [picture](mitcad/edit-02.png) | 6283.185307179588 / 9424.778 | native volume: 6283.185307, expected 9424.777961; STEP volume: 6283.185342, expected 9424.777961; bounds: [[-20.0, -20.0, 0.0], [20.0, 20.0, 5.0]], expected ((-20.0, -30.0, 0), (20.0, 30.0, 5)); 4 incorrect local material probes: [{'point': (-9, -19, 2.5), 'expected': True, 'actual': False}, {'point': (-9, 19, 2.5), 'expected': True, 'actual': False}, {'point': (9, -19, 2.5), 'expected': True, 'actual': False}, {'point': (9, 19, 2.5), 'expected': True, 'actual': False}] |
| b = 40 mm · [picture](mitcad/edit-03.png) | 6283.185307179588 / 6283.185 | PASS |
| b = 20 mm · [picture](mitcad/edit-04.png) | 3141.592653589794 / 3141.593 | PASS |

All local probe coordinates and expected values are in result.json.
