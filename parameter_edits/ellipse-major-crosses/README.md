# ellipse-major-crosses

The horizontal axis crosses the vertical axis and back.

Source: https://github.com/brainboxemb/lib.py.cad.cbf/issues/81

```python
from cbf import Ellipse, Parameter, Plane, Sketch

a = Parameter(40)
with Sketch(Plane.XY) as drawing:
    Ellipse(a, 20)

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
  "problem": "a=10 mm: native volume: 392.699082, expected 785.398163; STEP volume: 392.699082, expected 785.398163; bounds: [[-4.999999999999999, -5.0, 0.0], [5.000000000000001, 5.0, 5.0]], expected ((-5.0, -10.0, 0), (5.0, 10.0, 5)); 6 incorrect local material probes: [{'point': (-4, -4, 2.5), 'expected': True, 'actual': False}, {'point': (-4, 4, 2.5), 'expected': True, 'actual': False}, {'point': (0, -9, 2.5), 'expected': True, 'actual': False}, {'point': (0, 9, 2.5), 'expected': True, 'actual': False}, {'point': (4, -4, 2.5), 'expected': True, 'actual': False}, {'point': (4, 4, 2.5), 'expected': True, 'actual': False}]",
  "assertions": [
    "ASSERT FAILED: a=10 mm: native volume: 392.699082, expected 785.398163; STEP volume: 392.699082, expected 785.398163; bounds: [[-4.999999999999999, -5.0, 0.0], [5.000000000000001, 5.0, 5.0]], expected ((-5.0, -10.0, 0), (5.0, 10.0, 5)); 6 incorrect local material probes: [{'point': (-4, -4, 2.5), 'expected': True, 'actual': False}, {'point': (-4, 4, 2.5), 'expected': True, 'actual': False}, {'point': (0, -9, 2.5), 'expected': True, 'actual': False}, {'point': (0, 9, 2.5), 'expected': True, 'actual': False}, {'point': (4, -4, 2.5), 'expected': True, 'actual': False}, {'point': (4, 4, 2.5), 'expected': True, 'actual': False}]"
  ]
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 3141.5926535897925 / 3141.593 | PASS |
| a = 30 mm · [picture](solidcraft/edit-01.png) | 2356.1944901923443 / 2356.194 | PASS |
| a = 10 mm · [picture](solidcraft/edit-02.png) | 392.69908169872417 / 785.398 | native volume: 392.699082, expected 785.398163; STEP volume: 392.699082, expected 785.398163; bounds: [[-4.999999999999999, -5.0, 0.0], [5.000000000000001, 5.0, 5.0]], expected ((-5.0, -10.0, 0), (5.0, 10.0, 5)); 6 incorrect local material probes: [{'point': (-4, -4, 2.5), 'expected': True, 'actual': False}, {'point': (-4, 4, 2.5), 'expected': True, 'actual': False}, {'point': (0, -9, 2.5), 'expected': True, 'actual': False}, {'point': (0, 9, 2.5), 'expected': True, 'actual': False}, {'point': (4, -4, 2.5), 'expected': True, 'actual': False}, {'point': (4, 4, 2.5), 'expected': True, 'actual': False}] |
| a = 20 mm · [picture](solidcraft/edit-03.png) | 1570.7963267948967 / 1570.796 | PASS |
| a = 40 mm · [picture](solidcraft/edit-04.png) | 3141.5926535897925 / 3141.593 | PASS |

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
  "problem": "a=10 mm: native volume: 392.699082, expected 785.398163; STEP volume: 392.699084, expected 785.398163; bounds: [[-5.0, -5.0, 0.0], [5.0, 5.0, 5.0]], expected ((-5.0, -10.0, 0), (5.0, 10.0, 5)); 6 incorrect local material probes: [{'point': (-4, -4, 2.5), 'expected': True, 'actual': False}, {'point': (-4, 4, 2.5), 'expected': True, 'actual': False}, {'point': (0, -9, 2.5), 'expected': True, 'actual': False}, {'point': (0, 9, 2.5), 'expected': True, 'actual': False}, {'point': (4, -4, 2.5), 'expected': True, 'actual': False}, {'point': (4, 4, 2.5), 'expected': True, 'actual': False}]",
  "assertions": [
    "ASSERT FAILED: a=10 mm: native volume: 392.699082, expected 785.398163; STEP volume: 392.699084, expected 785.398163; bounds: [[-5.0, -5.0, 0.0], [5.0, 5.0, 5.0]], expected ((-5.0, -10.0, 0), (5.0, 10.0, 5)); 6 incorrect local material probes: [{'point': (-4, -4, 2.5), 'expected': True, 'actual': False}, {'point': (-4, 4, 2.5), 'expected': True, 'actual': False}, {'point': (0, -9, 2.5), 'expected': True, 'actual': False}, {'point': (0, 9, 2.5), 'expected': True, 'actual': False}, {'point': (4, -4, 2.5), 'expected': True, 'actual': False}, {'point': (4, 4, 2.5), 'expected': True, 'actual': False}]"
  ]
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 3141.592653589794 / 3141.593 | PASS |
| a = 30 mm · [picture](mitcad/edit-01.png) | 2356.1944901923453 / 2356.194 | PASS |
| a = 10 mm · [picture](mitcad/edit-02.png) | 392.6990816987242 / 785.398 | native volume: 392.699082, expected 785.398163; STEP volume: 392.699084, expected 785.398163; bounds: [[-5.0, -5.0, 0.0], [5.0, 5.0, 5.0]], expected ((-5.0, -10.0, 0), (5.0, 10.0, 5)); 6 incorrect local material probes: [{'point': (-4, -4, 2.5), 'expected': True, 'actual': False}, {'point': (-4, 4, 2.5), 'expected': True, 'actual': False}, {'point': (0, -9, 2.5), 'expected': True, 'actual': False}, {'point': (0, 9, 2.5), 'expected': True, 'actual': False}, {'point': (4, -4, 2.5), 'expected': True, 'actual': False}, {'point': (4, 4, 2.5), 'expected': True, 'actual': False}] |
| a = 20 mm · [picture](mitcad/edit-03.png) | 1570.796326794897 / 1570.796 | PASS |
| a = 40 mm · [picture](mitcad/edit-04.png) | 3141.592653589794 / 3141.593 | PASS |

All local probe coordinates and expected values are in result.json.
