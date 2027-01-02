# vertical-bridge

Original separate X bridge, four dovetail tails and all final edge rounds.

Source: https://github.com/brainboxemb/catalog.cad.cbpf/tree/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/components/acrylic_letter_clamp

```python
"""Original separate X bridge with four vertical dovetails and final edge rounds."""
from cbf import Edges, Outline, Parameter, Plane, Sketch

fillet_radius_mm = Parameter(0.2)
def outline(points):
    """Draw a closed planar polygon in the current sketch."""
    path = Outline(*points[0])
    for point in points[1:]:
        path.line_to(*point)
    path.close()


tip = 3 * 2**0.5
quadrant = [(tip,0),(10,7),(23.8,7),(28.8,5.5),(28.8,14.5),
            (23.8,13),(10,13),(0,tip)]
upper = quadrant + [(-x,y) for x,y in reversed(quadrant[:-1])]
points = upper + [(x,-y) for x,y in reversed(upper[1:-1])]

with Sketch(Plane.XY.offset(10)) as profile:
    outline(points)
bridge = profile.extrude(3)
model = bridge.fillet(fillet_radius_mm, Edges.around(bridge.side),
                      Edges.around(bridge.top), Edges.around(bridge.bottom))
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 2231.2980102630822,
    "bounds": [
      [
        -28.8,
        -14.431193869821788,
        10
      ],
      [
        28.8,
        14.431193869821788,
        13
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
        "volume": 2231.2980102423617,
        "bounds": [
          [
            -28.8,
            -14.43119386982179,
            9.999999999999998
          ],
          [
            28.8,
            14.43119386982179,
            13.0
          ]
        ]
      }
    ],
    "volume": 2231.2980102423617,
    "bounds": [
      [
        -28.8,
        -14.43119386982179,
        9.999999999999998
      ],
      [
        28.8,
        14.43119386982179,
        13.0
      ]
    ]
  },
  "step_volume": 2231.2980102423685,
  "step_fixed_volume": 2231.298010991167,
  "step_integration_error": 5.633017898009003e-11,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 2231.2980102423617 / 2231.298 | PASS |
| fillet_radius_mm = 0.15 mm · [picture](solidcraft/edit-01.png) | 2233.503351225272 / 2233.503 | PASS |
| fillet_radius_mm = 0.2 mm · [picture](solidcraft/edit-02.png) | 2231.2980102423617 / 2231.298 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 2231.2980102630822,
    "bounds": [
      [
        -28.8,
        -14.431193869821788,
        10
      ],
      [
        28.8,
        14.431193869821788,
        13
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
        "volume": 2231.2980102423667,
        "bounds": [
          [
            -28.8,
            -14.431193869821788,
            10.0
          ],
          [
            28.8,
            14.431193869821788,
            13.0000001
          ]
        ]
      }
    ],
    "volume": 2231.2980102423667,
    "bounds": [
      [
        -28.8,
        -14.431193869821788,
        10.0
      ],
      [
        28.8,
        14.431193869821788,
        13.0000001
      ]
    ]
  },
  "step_volume": 2231.2980102431484,
  "step_fixed_volume": 2231.2980102431347,
  "step_integration_error": 2.594062330057286e-15,
  "problem": null,
  "assertions": []
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 2231.2980102423667 / 2231.298 | PASS |
| fillet_radius_mm = 0.15 mm · [picture](mitcad/edit-01.png) | 2233.5033512252726 / 2233.503 | PASS |
| fillet_radius_mm = 0.2 mm · [picture](mitcad/edit-02.png) | 2231.2980102423667 / 2231.298 | PASS |

All local probe coordinates and expected values are in result.json.
