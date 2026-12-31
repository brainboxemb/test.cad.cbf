# Native Hole feature patterns

This investigation supports [CBF issue #96](https://github.com/brainboxemb/lib.py.cad.cbf/issues/96), independently of the proposed API design.

## Existing evidence

CBPF has native integration tests for direct applied holes in linear, circular and path patterns, and for groups of a hole plus chamfers and editable rectangular patterns. [Source at e0e84495](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/integration/forge/test_direct_hole_pattern_native.py). CBPF uses SolidCraft. That evidence does not establish MitCAD support.

CBF main at 912e4666 excludes Hole from feature selection; the public example in model.py is the separate reproduction. The native experiment bypasses that selection and uses one actual Hole followed by a native rectangular feature pattern. It does not patch CBF or substitute a cylinder cut.

## Model and calculation

Plate 100 x 40 x 10 mm, centered at the origin. First hole at (-40,0,5), diameter 5 mm. Pitch 20 mm. Initial count 3, then 5, diameter 6, count 2, diameter 5, count 3. Two cases: through hole and 90 degree countersink with 10 mm head. Save and reopen before edits.

Volume is plate volume minus count times the cylinder volume plus any additional countersink frustum removal. Independent STEP material probes check active and inactive positions and the head. Raw commands, responses, native file, STEP states and JSON results are retained as CI artifacts. A native refusal or wrong geometry is not treated as a pass.

## Reproduce

Use the repository's normal CAD container and validation requirements. This workflow pins CBF to 912e4666 separately from the main suite.

```sh
python -m probes.hole_pattern.run --cad solidcraft
python -m probes.hole_pattern.run --cad mitcad
```

Output: build/probes/hole_pattern/<backend>/. The two native cases do not count as public CBF scenario passes. They investigate linear feature repetition and parameter editing only; no claims about thread patterns, arbitrary feature groups or other layouts.

## Observed results — 31 December 2026

[Native investigation run 52948692499](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52948692499), CBF 912e4666, container v0.3.20.

| Test | SolidCraft | MitCAD |
| --- | --- | --- |
| Public CBF Hole selection for pattern | InvalidModelError | InvalidModelError |
| Direct native through Hole pattern | 7/7 states passed | 7/7 states passed |
| Direct native countersink pattern | 7/7 states passed | 7/7 states passed |

Both engines accepted the native Hole feature as the pattern source. Both
retained geometry through native save/reopen, then count 3→5→2→3 and diameter
5→6→5 changes. All 28 measured states and their 700 independent material probes
passed, including the volume and bounds checks. No cylinder substitution or CBF
source change was made. These results establish native support for this linear
feature pattern, not for every possible layout, thread or finish group.
