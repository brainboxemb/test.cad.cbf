# refuse-missing-edge

Refuse a removed face instead of selecting another edge.

Source: CBF EDGE-01

```python
from cbf import Box, Edges

plate = Box(60, 40, 10)
model = (plate - Box(20, 60, 20).move(x=30)).fillet(1, Edges.between(plate.top, plate.right))
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

```json
{
  "expected": {
    "volume": null,
    "bounds": null,
    "solids": null,
    "error": "No edge found",
    "parts": []
  },
  "measured": null,
  "step_volume": null,
  "step_fixed_volume": null,
  "step_integration_error": null,
  "problem": "/__w/test.cad.cbf/test.cad.cbf/cases/regression/refuse-missing-edge/model.py:4: No edge found for Edges.between(Box.top, Box.right).",
  "assertions": []
}
```

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

```json
{
  "expected": {
    "volume": null,
    "bounds": null,
    "solids": null,
    "error": "No edge found",
    "parts": []
  },
  "measured": null,
  "step_volume": null,
  "step_fixed_volume": null,
  "step_integration_error": null,
  "problem": "/__w/test.cad.cbf/test.cad.cbf/cases/regression/refuse-missing-edge/model.py:4: No edge found for Edges.between(Box.top, Box.right).",
  "assertions": []
}
```
