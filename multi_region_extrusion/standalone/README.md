# standalone

Extrude all three disconnected circles once: standalone

Source: https://github.com/brainboxemb/lib.py.cad.cbpf/issues/440

```python
"""Extrude all three regions as separate solid bodies."""

from cbf import Circle, Parameter, Plane, Sketch

diameter_mm = Parameter(4)
length_mm = Parameter(40)

with Sketch(Plane.XZ) as ribs:
    Circle(d=diameter_mm).at(x=-20, y=-8)
    Circle(d=diameter_mm).at(x=-20, y=0)
    Circle(d=diameter_mm).at(x=-20, y=8)

model = ribs.extrude(length_mm, centered=True)
```

## solidcraft: DOCUMENTED / OPEN

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

Finding: [QF-013-SC](../../findings.md) · documented · raw result: failed

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 1507.9644737231006,
    "bounds": [
      [
        -22.0,
        -20.0,
        -10.0
      ],
      [
        -18.0,
        20.0,
        10.0
      ]
    ],
    "solids": 3,
    "error": null,
    "parts": []
  },
  "measured": {
    "solids": 1,
    "parts": [
      {
        "volume": 1507.9644737231008,
        "bounds": [
          [
            -22.0,
            -20.0,
            -10.0
          ],
          [
            -18.0,
            20.000000000000004,
            10.0
          ]
        ]
      }
    ],
    "volume": 1507.9644737231008,
    "bounds": [
      [
        -22.0,
        -20.0,
        -10.0
      ],
      [
        -18.0,
        20.000000000000004,
        10.0
      ]
    ]
  },
  "step_volume": 1507.9644737231006,
  "step_fixed_volume": 1507.9644737231004,
  "step_integration_error": 3.5527136788005006e-16,
  "problem": "as built: solid count: 1, expected 3\ndiameter_mm=6 mm: solid count: 1, expected 3\nlength_mm=48 mm: solid count: 1, expected 3\ndiameter_mm=4 mm: solid count: 1, expected 3\nlength_mm=40 mm: solid count: 1, expected 3",
  "assertions": [
    "ASSERT FAILED: as built: solid count: 1, expected 3\ndiameter_mm=6 mm: solid count: 1, expected 3\nlength_mm=48 mm: solid count: 1, expected 3\ndiameter_mm=4 mm: solid count: 1, expected 3\nlength_mm=40 mm: solid count: 1, expected 3"
  ]
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 1507.9644737231008 / 1507.964 | solid count: 1, expected 3 |
| diameter_mm = 6 mm · [picture](solidcraft/edit-01.png) | 3392.920065876975 / 3392.920 | solid count: 1, expected 3 |
| length_mm = 48 mm · [picture](solidcraft/edit-02.png) | 4071.5040790523703 / 4071.504 | solid count: 1, expected 3 |
| diameter_mm = 4 mm · [picture](solidcraft/edit-03.png) | 1809.5573684677213 / 1809.557 | solid count: 1, expected 3 |
| length_mm = 40 mm · [picture](solidcraft/edit-04.png) | 1507.9644737231008 / 1507.964 | solid count: 1, expected 3 |

All local probe coordinates and expected values are in result.json.

## mitcad: DOCUMENTED / OPEN

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

Finding: [QF-013-MC](../../findings.md) · documented · raw result: failed

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 1507.9644737231006,
    "bounds": [
      [
        -22.0,
        -20.0,
        -10.0
      ],
      [
        -18.0,
        20.0,
        10.0
      ]
    ],
    "solids": 3,
    "error": null,
    "parts": []
  },
  "measured": {
    "solids": 1,
    "parts": [
      {
        "volume": 1507.9644737231006,
        "bounds": [
          [
            -22.0,
            -20.0,
            -10.0
          ],
          [
            -18.0,
            20.0,
            10.0
          ]
        ]
      }
    ],
    "volume": 1507.9644737231006,
    "bounds": [
      [
        -22.0,
        -20.0,
        -10.0
      ],
      [
        -18.0,
        20.0,
        10.0
      ]
    ]
  },
  "step_volume": 1507.9644737231006,
  "step_fixed_volume": 1507.9644737231004,
  "step_integration_error": 2.1203697876423447e-16,
  "problem": "as built: solid count: 1, expected 3\ndiameter_mm=6 mm: solid count: 1, expected 3\nlength_mm=48 mm: solid count: 1, expected 3\ndiameter_mm=4 mm: solid count: 1, expected 3\nlength_mm=40 mm: solid count: 1, expected 3",
  "assertions": [
    "ASSERT FAILED: as built: solid count: 1, expected 3\ndiameter_mm=6 mm: solid count: 1, expected 3\nlength_mm=48 mm: solid count: 1, expected 3\ndiameter_mm=4 mm: solid count: 1, expected 3\nlength_mm=40 mm: solid count: 1, expected 3"
  ]
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 1507.9644737231006 / 1507.964 | solid count: 1, expected 3 |
| diameter_mm = 6 mm · [picture](mitcad/edit-01.png) | 3392.9200658769755 / 3392.920 | solid count: 1, expected 3 |
| length_mm = 48 mm · [picture](mitcad/edit-02.png) | 4071.504079052372 / 4071.504 | solid count: 1, expected 3 |
| diameter_mm = 4 mm · [picture](mitcad/edit-03.png) | 1809.5573684677204 / 1809.557 | solid count: 1, expected 3 |
| length_mm = 40 mm · [picture](mitcad/edit-04.png) | 1507.9644737231006 / 1507.964 | solid count: 1, expected 3 |

All local probe coordinates and expected values are in result.json.
