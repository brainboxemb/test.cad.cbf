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

## Complete sketch extrusions (2027-01-01)

[CBPF #440 / S0194](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/440)
and [#1203 / S0195](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/1203)
are covered by two separate families. multi_region_extrusion draws three
circles independently; patterned_sketch_extrusion uses one circle with
CBF's centered Linear sketch pattern. Both apply the complete sketch once.
The analytic checks measure volume, bounds, local material, and parameter
edits. The patterned cases also change and restore pitch. Native command
and per-face assertions from CBPF are not ported.

Focused [run 53183207326](https://github.com/brainboxemb/test.cad.cbf/actions/runs/53183207326)
on CBF commit 9d4be4a14e9d6f5f99833fddf36f72affd044254 passed both applied
join/cut families in both CAD programs. The standalone model exports three
STEP solids with correct geometry, but Forge.measure() returns one entry;
[CBF #121](https://github.com/brainboxemb/lib.py.cad.cbf/issues/121) asks
whether the API measures bodies or individual solids. No expectation was
relaxed. Rechecking on v0.4.0 is still open.

## Inclined Clevis Bracket and Counterbored C-Bracket

Ported the two original catalog tutorials at the immutable sources linked in the family verifier. The CBF 0.4.0 grouped mirror is used for the clevis ear, boss and bore. CBF has no asymmetric chamfer in the public API at this revision; the C-bracket uses an equivalent triangular cut. The outer rectangle is written as a named outline for the upper-face native hole. The original size, volume, orientation and five parameter edits per model remain independent test targets; the local material probes add checks for both ears, both jaws and the two coaxial bore intervals. Native feature-history equivalence, saved reopen and exact STEP comparison have not yet been ported. Test both backends before claiming support.

The original clevis passes SolidCraft and is refused by CBF's MitCAD translator before it issues the grouped mirror command. The cause of the intended operation's failure is not established as a native MitCAD limitation; CBF transforms the sketch subtraction into a solid cut. The original C-bracket is refused on both at its named-face Hole placement; see CBF #122. Both retain their original expected geometry. Separate controls passed on both backends in run 53269167386. Direct native MitCAD 0.98.0 [run 53270027085](https://github.com/brainboxemb/test.cad.cbf/actions/runs/53270027085) passed an annular Extrude Join and Feature Mirror without a Combine (one body, expected and measured volumes 33036.725576 and 34073.451151 mm³). This proves the simplified intended operation is supported. Track the CBF translation problem in [CBF #124](https://github.com/brainboxemb/lib.py.cad.cbf/issues/124); full native clevis verification is still open. No limitation accepted. Focused original results: run 53267976313.

## Split Clamp Block

The original catalog source [43d3852c](https://github.com/brainboxemb/catalog.cad.cbpf/blob/43d3852c03816ca9e5d5a1cfe9202ad470f85de4/models/basic/split_clamp_block/cbpf/split_clamp_block.py) is ported as tutorial_brackets/split-clamp-block. The named-outline face pairs express the intended original contour rims, shared slit edges and groove lips, replacing CBPF's whole-profile selectors. The model retains the original construction order, pattern, two feature mirrors and seven fillet radii. Independent nominal geometry and nine edit targets come from the catalog; additional rib-count targets use the half-cylinder and round-end formula. Local material checks distinguish holes, rib ends and groove floors. Width, height and depth edit reference volumes and exact surface comparisons are not yet ported. The actual CBF result is pending; this is a candidate, not an accepted port.

The original case was refused on both backends in [53301762315](https://github.com/brainboxemb/test.cad.cbf/actions/runs/53301762315). CBF's SolidCraft path rejects the dynamic number of rib-end fillet edges; its MitCAD path rejects a variable-count joined sketch pattern earlier. A separate fixed-three-rib control keeps all geometry and nine dimension edits but does not claim support for count edits. The original case still expects success, including count edits. This distinguishes unsupported behavior from the remaining geometry.

Both fixed-count controls built and executed every original dimension edit and restoration in run 53302109381. The only reported verification failures were the independent native/STEP volume checks, including nominal +0.071379 mm³, consistent with the separate catalog discrepancy #694. This does not establish the geometric cause in MitCAD. The variable-count cases remain failing and are tracked in [CBF #125](https://github.com/brainboxemb/lib.py.cad.cbf/issues/125). No tolerance or acceptance changed.
