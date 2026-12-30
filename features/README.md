# Test families

Each feature describes the behavior and lists concrete cases. The Python case definitions contain the model source, analytic geometry and local material probes. The same scenarios run for both backends.

| Feature | Cases | Purpose |
| --- | ---: | --- |
| [Nested boolean combinations](combining.feature) | 66 | The occupied x intervals, gaps, volume and outer bounds must match set arithmetic. |
| [Select the correct edge of equal holes](edges.feature) | 64 | Only the named rim changes; all other rims and hole centers retain the specified material. |
| [Track faces through topology changes](topology.feature) | 12 | All surviving portions of the merged top are chamfered, including after a slot and rotation. |
| [Pattern, mirror and selective chamfer](patterns.feature) | 24 | Only the selected row and end are chamfered, including after rotation. |
| [Port earlier CAD regressions](regression.feature) | 12 | The model must satisfy the independently specified geometry or the specified refusal. | 
| [3D boolean combinations](combining_3d.feature) | 48 | Every independently partitioned rectangular cell must have the expected material. |
| [Split and cut disconnected pieces](split.feature) | 24 | Both retained legs must receive the holes and, when requested, the correct top chamfers. |

**Total: 250 scenarios per CAD backend.** A passing volume alone is not sufficient.
