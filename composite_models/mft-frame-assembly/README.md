# mft-frame-assembly

Asymmetric T-slot rail geometry and hole stations must rotate with the linked occurrence.

Source: https://github.com/brainboxemb/catalog.cad.cbpf/tree/main/models/assemblies/simple_mft_assembly

```python
"""Worktop, handed rail occurrences and two linked cross supports."""
from cbf import Axis, Box, Component, Cylinder, Linear, Outline, Plane, Rectangular, Sketch, component


@component
class Rail:
    def build(self):
        # The T-slot is off center. The side bores are not symmetric in Y.
        with Sketch(Plane.XZ) as section:
            (
                Outline(-10, 0).line_to(10, 0).line_to(10, 20)
                .line_to(5, 20).line_to(5, 17).line_to(8, 17)
                .line_to(8, 12).line_to(-4, 12).line_to(-4, 17)
                .line_to(-1, 17).line_to(-1, 20).line_to(-10, 20).close()
            )
        rail = section.extrude(100, centered=True)
        bolt = Cylinder(d=5, h=26, axis=Axis.X).move(y=-32, z=7)
        return rail - bolt.pattern(Linear(2, y=52))


@component
class CrossSupport:
    def build(self):
        beam = Box(70, 10, 6)
        screw = Cylinder(d=6, h=12).move(x=-25)
        return beam - screw.pattern(Linear(2, x=50))


with Component("MFT frame") as model:
    with Component("Rails"):
        first = Rail().at(x=-45)
        first.copy().rotate(z=180).at(x=45)
    with Component("Cross supports"):
        beam = CrossSupport().at(y=-40, z=13)
        beam.copy().at(y=40, z=13)
    with Component("Worktop"):
        top = Box(70, 100, 12).move(z=26)
        hole = Cylinder(d=8, h=20).move(x=-20, y=-36, z=26)
        top - hole.pattern(Rectangular(3, 4, x=20, y=24))
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 147312.39018615882,
    "bounds": [
      [
        -55,
        -50,
        0
      ],
      [
        55,
        50,
        32
      ]
    ],
    "solids": 5,
    "error": null,
    "parts": []
  },
  "measured": {
    "solids": 5,
    "parts": [
      {
        "volume": 76761.77052612907,
        "bounds": [
          [
            -35.0,
            -50.0,
            20.0
          ],
          [
            35.0,
            50.0,
            32.0
          ]
        ]
      },
      {
        "volume": 3860.7079934123026,
        "bounds": [
          [
            -35.0,
            -45.0,
            10.0
          ],
          [
            35.0,
            -35.0,
            16.0
          ]
        ]
      },
      {
        "volume": 3860.7079934123026,
        "bounds": [
          [
            -35.0,
            35.0,
            10.0
          ],
          [
            35.0,
            45.0,
            16.0
          ]
        ]
      },
      {
        "volume": 31414.601836602553,
        "bounds": [
          [
            -55.0,
            -50.0,
            0.0
          ],
          [
            -35.0,
            50.0,
            20.0
          ]
        ]
      },
      {
        "volume": 31414.601836602553,
        "bounds": [
          [
            35.0,
            -50.0,
            0.0
          ],
          [
            55.0,
            50.0,
            20.0
          ]
        ]
      }
    ],
    "volume": 147312.39018615877,
    "bounds": [
      [
        -55.0,
        -50.0,
        0.0
      ],
      [
        55.0,
        50.0,
        32.0
      ]
    ]
  },
  "step_volume": 147312.39018615882,
  "step_fixed_volume": 147312.39018615888,
  "step_integration_error": 6.361109362927044e-16,
  "problem": null,
  "assertions": []
}
```

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 147312.39018615882,
    "bounds": [
      [
        -55,
        -50,
        0
      ],
      [
        55,
        50,
        32
      ]
    ],
    "solids": 5,
    "error": null,
    "parts": []
  },
  "measured": {
    "solids": 5,
    "parts": [
      {
        "volume": 31414.60183660257,
        "bounds": [
          [
            -55.0,
            -50.0,
            0.0
          ],
          [
            -35.0,
            50.0,
            20.0
          ]
        ]
      },
      {
        "volume": 31414.60183660257,
        "bounds": [
          [
            35.0,
            -50.0,
            0.0
          ],
          [
            55.0,
            50.0,
            20.0
          ]
        ]
      },
      {
        "volume": 3860.707993412303,
        "bounds": [
          [
            -35.0,
            -45.0,
            10.0
          ],
          [
            35.0,
            -35.0,
            16.0
          ]
        ]
      },
      {
        "volume": 3860.707993412303,
        "bounds": [
          [
            -35.0,
            35.0,
            10.0
          ],
          [
            35.0,
            45.0,
            16.0
          ]
        ]
      },
      {
        "volume": 76761.77052612904,
        "bounds": [
          [
            -35.0,
            -50.0,
            20.0
          ],
          [
            35.0,
            50.0,
            32.0
          ]
        ]
      }
    ],
    "volume": 147312.3901861588,
    "bounds": [
      [
        -55.0,
        -50.0,
        0.0
      ],
      [
        55.0,
        50.0,
        32.0
      ]
    ]
  },
  "step_volume": 147312.39018615885,
  "step_fixed_volume": 147312.39018615847,
  "step_integration_error": 3.76954628914195e-16,
  "problem": null,
  "assertions": []
}
```
