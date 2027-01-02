# Test families

Each feature describes the behavior and lists concrete cases. Each case has a separate checked-in model.py under cases/; each family has a verify.py with analytic geometry and local material probes. The same scenarios run for both backends.

| Feature | Cases | Purpose |
| --- | ---: | --- |
| [Nested boolean combinations](combining.feature) | 66 | The occupied x intervals, gaps, volume and outer bounds must match set arithmetic. |
| [Select the correct edge of equal holes](edges.feature) | 64 | Only the named rim changes; all other rims and hole centers retain the specified material. |
| [Track faces through topology changes](topology.feature) | 12 | All surviving portions of the merged top are chamfered, including after a slot and rotation. |
| [Pattern, mirror and selective chamfer](patterns.feature) | 24 | Only the selected row and end are chamfered, including after rotation. |
| [Port earlier CAD regressions](regression.feature) | 12 | The model must satisfy the independently specified geometry or the specified refusal. | 
| [3D boolean combinations](combining_3d.feature) | 48 | Every independently partitioned rectangular cell must have the expected material. |
| [Split and cut disconnected pieces](split.feature) | 24 | Both retained legs must receive the holes and, when requested, the correct top chamfers. |
| [Named sketch faces after booleans](sketch_faces.feature) | 32 | Only the corner between the chosen segment faces is modified. |
| [Shell and cut merged faces](shell.feature) | 12 | All three source faces refer to the same opening, and the floor has exactly the requested holes. |
| [Combined worktop geometry](worktop.feature) | 12 | Revolved bores, diagonal through slots and both types of chamfer retain their locations and dimensions. |
| [Follow a partially clipped merged face](clipped_faces.feature) | 16 | Either surviving pocket floor must find the same edge, even when its sampling point is outside the stock. |

| [Native parameter changes](parameter_edits.feature) | 17 | Edit parameters in the live design and measure every state, including return to the start. |
| [Native CAD command history](native_history.feature) | 7 | Separate geometry from native operation selection. |

| [Native parameters in primitive and finishing operations](parameter_primitives.feature) | 12 | Change primitive sizes, finishing dimensions and placement in the native design, then return to the start. |

| [Nested and redirected through cuts](through_patterns.feature) | 20 | Native grid, expanded patterns, mirrored holes, separate plates, off-plane cuts and thickness edits. |

| [Practical composite models](composite_models.feature) | 11 | Catalog-inspired parts and a nested linked assembly. |

| [Native feature chains](feature_chains.feature) | 14 | Multi-step patterns, compound tool controls, editable grid and finished rounded rectangle. |

| [Actual catalog Corner Bracket](corner_bracket.feature) | 11 | Full original variants, native seat patterns, finishing and cumulative edits, plus two diagnostic stages. |

| [Actual Acrylic Letter Clamp](acrylic_letter.feature) | 22 | All three original assemblies, part tests, native edits and loft controls. |

| [Actual MFT Flex Bench Dog](flex_bench_dog.feature) | 7 | Original baseline, rounded roof strategies and true vertical arches. |

| [Actual MFT rail parts](mft_rail.feature) | 7 | Corner insert and both handed corner and seam supports. |

| [Bathroom Gap Shelf](bathroom_shelf.feature) | 16 | Four complete printed parts, guide hardware, seven- and 31-solid assemblies, original versus CBF Dovetail. |

| [Actual HUB75 Panel](hub75_panel.feature) | 6 | Basic, full detailed housing and eight-body assembly, native hole and taper alternatives, nominal reopen. |

| [SolidCraft upstream regressions](solidcraft_oracle.feature) | 8 | Four original high-value cases and independent construction controls. |

| [Guide Rail Square](guide_rail_square.feature) | 14 | Original/API printed parts, linked-angle failures, fixed controls and full rail assemblies. |

| [Upstream CBF issue reproductions](upstream_regressions.feature) | 4 | Hole from a pocket floor and invariant configuration anchor; independent controls. |

| [Public API geometry](api_geometry.feature) | 7 | Countersinks, counterbores, drill points, scale order and print compensation. |

| [Complete multi-region extrusion](multi_region_extrusion.feature) | 3 | Standalone multiple bodies, symmetric join and cut from one sketch. |

| [Patterned sketch extrusion](patterned_sketch_extrusion.feature) | 2 | One linked circle pattern, symmetric join and cut, pitch and size edits. |

| [Actual tutorial parts](tutorial_brackets.feature) | 5 | Original clevis, C-bracket, Split Clamp Block and separate geometry controls. |

**Total: 515 scenarios per CAD backend.** A passing volume alone is not sufficient.
