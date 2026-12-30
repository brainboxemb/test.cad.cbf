# Migration from CBPF

CBF is a new library, not a compatible rename. Port the modeling intent and
independent geometric checks, not the old private IR, native command assertions
or backend session fixtures.

| CBPF source (main at e0e84495) | CBF qualification cases | Changes and checks not yet ported |
| --- | --- | --- |
| [test_direct_hole_pattern_native.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/integration/forge/test_direct_hole_pattern_native.py) | regression/circular-* | Hole.on and applied-feature pattern replaced by a cylinder cutter pattern, followed by two face-based chamfers. New radial point checks. Native feature count and save/reopen edits not ported. |
| [test_composed_cut_pattern_native.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/integration/forge/test_composed_cut_pattern_native.py) | regression/composed-blind-* | Composed cylinder/frustum cutter retained, dimensions simplified to one linear row. Independent bore volume and floor checks. Four grids, parameter edits and native feature assertions not ported. |
| [test_boolean_join_edges_native.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/integration/forge/test_boolean_join_edges_native.py) | regression/join-root-* | Named operand face selectors become Edges.between(base.top, lip.left). Simplified one-lip box geometry, analytic added material and point checks. Mirrored lugs, native cylindrical axis inspection and saved edits not ported. |

## Existing CBF cases extended

| Source | Extension |
| --- | --- |
| EDGE-04, moved hole | Four identical holes, both rims, two radii, chamfer/fillet and rotation. Local probes detect the wrong hole even when volume matches. |
| EDGE-05, merged faces | Three boxes, each source top selected, with and without a slot that removes the middle sampling point; rotation added. |
| PATTERN-03 and MIRROR-02 | Equal mirrored rows, select either row and either rim, repeat at different counts and rotation. |
| CUT-01 through CUT-04, JOIN and INTER | Systematic nested expressions with independent cell occupancy and explicit gap checks. |
| EDGE-01 | Missing-edge refusal retained. |

These are initial adaptations, not a complete migration of CBPF tests. Remaining
high-value sources include combined worktop geometry, bolted flange, rounded
mirrored cross, linked component placements and parameter-driven saved edits.
