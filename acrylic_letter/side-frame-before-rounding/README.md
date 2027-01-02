# side-frame-before-rounding

Original hooked X-frame and side guide cuts, intermediate immediately before final all-edge rounding.

Source: https://github.com/brainboxemb/catalog.cad.cbpf/tree/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/components/acrylic_letter_clamp

```python
"""Original side-guide frame immediately before its final all-edge fillet."""
from cbf import Outline, Plane, Rectangle, Sketch

# Original catalog hooked cross-section, with 4 mm raised rail extensions.
left = [
    (-33.2, -3.2), (-27, -3.2), (-26, -1.7), (-26, -0.2),
    (-30.2, -0.2), (-30.2, 2.7), (-30, 3.2), (-30, 4.7),
    (-30.2, 5.2), (-30.2, 10),
]
right = [(-x, z) for x, z in reversed(left)]
points = left + right + [
    (33.2, 7), (37.2, 7), (37.2, 15), (33.2, 15),
    (33.2, 13), (-33.2, 13), (-33.2, 15),
    (-37.2, 15), (-37.2, 7), (-33.2, 7),
]


def outline(points):
    """Draw one closed polygon in the current sketch."""
    path = Outline(*points[0])
    for point in points[1:]:
        path.line_to(*point)
    path.close()


with Sketch(Plane.XZ) as section:
    outline(points)
frame = section.extrude(56, centered=True)

# Retain the original X brace and four retaining pads.
tip = 3 * 2**0.5
side = [(tip, 0), (10, -7), (24, -7), (24, 7), (10, 7)]
end = [(0, tip), (10, 13), (24, 13), (24, 29),
       (-24, 29), (-24, 13), (-10, 13)]
with Sketch(Plane.XY.offset(10)) as openings:
    outline(side)
    outline([(-x, y) for x, y in reversed(side)])
    outline(end)
    outline([(x, -y) for x, y in reversed(end)])
frame = frame - openings.extrude(4)

with Sketch(Plane.XY.offset(-4.2)) as pads:
    Rectangle(90, 12)
    Rectangle(90, 18).at(y=23)
    Rectangle(90, 18).at(y=-23)
frame = frame - pads.extrude(11.2)

# Two longitudinal dovetail sockets, preserving the original flank slope.
groove = [(34.2, 8.6), (38.2, 11 - 1.4 + 1/3),
          (38.2, 11 + 1.4 - 1/3), (34.2, 13.4)]
with Sketch(Plane.XZ) as guides:
    outline(groove)
    outline([(-x, z) for x, z in reversed(groove)])
model = frame - guides.extrude(58, centered=True)
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 9578.349350086162,
    "bounds": [
      [
        -37.2,
        -28,
        -3.2
      ],
      [
        37.2,
        28,
        15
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
        "volume": 9578.34935008605,
        "bounds": [
          [
            -37.2,
            -28.000000000000014,
            -3.2
          ],
          [
            37.2,
            28.0,
            15.0
          ]
        ]
      }
    ],
    "volume": 9578.34935008605,
    "bounds": [
      [
        -37.2,
        -28.000000000000014,
        -3.2
      ],
      [
        37.2,
        28.0,
        15.0
      ]
    ]
  },
  "step_volume": 9578.349350086051,
  "step_fixed_volume": 9578.349350086051,
  "step_integration_error": 9.18974461892809e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 9578.34935008605 / 9578.349 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 9578.349350086162,
    "bounds": [
      [
        -37.2,
        -28,
        -3.2
      ],
      [
        37.2,
        28,
        15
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
        "volume": 9578.34935008605,
        "bounds": [
          [
            -37.2,
            -28.0,
            -3.2
          ],
          [
            37.2,
            28.0,
            15.0
          ]
        ]
      }
    ],
    "volume": 9578.34935008605,
    "bounds": [
      [
        -37.2,
        -28.0,
        -3.2
      ],
      [
        37.2,
        28.0,
        15.0
      ]
    ]
  },
  "step_volume": 9578.34935008631,
  "step_fixed_volume": 9578.349350086317,
  "step_integration_error": 3.8064789415719685e-16,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 9578.34935008605 / 9578.349 | PASS |

All local probe coordinates and expected values are in result.json.
