# Migration from CBPF

CBF is a new library, not a compatible rename. Port the modeling intent and
independent geometric checks, not the old private IR, native command assertions
or backend session fixtures.

| CBPF source (main at e0e84495) | CBF test cases | Changes and checks not yet ported |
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
high-value sources include bolted flange, rounded
mirrored cross, linked component placements and parameter-driven saved edits.

## Combined worktop

[CBPF test_combined_worktop_geometry.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/integration/forge/test_combined_worktop_geometry.py)
is adapted in worktop/*. The stock, corner chamfers, four revolved lead-in bores
and diagonal slot geometry are retained. The source now uses CBF's Outline,
Rectangular and Circular layouts and face-based edge selectors. Four circularly
repeated diagonal slots replace the older native feature pattern and mirror group.
Twelve dimension combinations are rebuilt from Python. Analytic volume and local
probes verify both types of opening and the chamfers. The linked second component,
native timeline assertions, save/reopen and native parameter editing are not yet
ported; the new tests do not claim those behaviors are verified.

## Inclined Clevis Bracket and Counterbored C-Bracket

Ported the two original catalog tutorials at the immutable sources linked in the family verifier. The CBF 0.4.0 grouped mirror is used for the clevis ear, boss and bore. CBF has no asymmetric chamfer in the public API at this revision; the C-bracket uses an equivalent triangular cut. The outer rectangle is written as a named outline for the upper-face native hole. The original size, volume, orientation and five parameter edits per model remain independent test targets; the local material probes add checks for both ears, both jaws and the two coaxial bore intervals. Native feature-history equivalence, saved reopen and exact STEP comparison have not yet been ported. Test both backends before claiming support.
