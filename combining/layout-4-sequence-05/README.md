# layout-4-sequence-05

Refuse a subsequent operation with a completely removed operand.

Source: New extended case

```python
from cbf import Box

a = Box(40, 20, 10).move(x=0)
b = Box(10, 20, 10).move(x=0)
c = Box(36, 20, 10).move(x=0)
d = Box(4, 20, 10).move(x=-12)
model = a - (b - c)
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

```json
{
  "expected": {
    "volume": null,
    "bounds": null,
    "solids": null,
    "error": "Nothing is left",
    "parts": []
  },
  "measured": null,
  "step_volume": null,
  "step_fixed_volume": null,
  "step_integration_error": null,
  "problem": "Nothing is left of a solid that is used in another operation.",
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
    "error": "Nothing is left",
    "parts": []
  },
  "measured": null,
  "step_volume": null,
  "step_fixed_volume": null,
  "step_integration_error": null,
  "problem": "Nothing is left of a solid that is used in another operation.",
  "assertions": []
}
```
