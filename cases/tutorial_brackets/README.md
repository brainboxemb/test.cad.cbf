# Original tutorial brackets

The original models retain the catalog geometry and five independent parameter edits, restoring nominal after each edit. The original C-bracket uses a triangular cut for its unequal rear bevel, because CBF v0.4.0 supports equal setbacks only.

## Original model results on v0.4.0

| Model | SolidCraft | MitCAD |
| --- | --- | --- |
| Inclined Clevis Bracket | Pass, including edits | CBF refuses the grouped mirror before native execution |
| Counterbored C-Bracket | Refused: named face for Hole | Same refusal |

[Focused run 53267976313](https://github.com/brainboxemb/test.cad.cbf/actions/runs/53267976313). The clevis refusal matches the restriction documented by [CBF's mirror API](https://github.com/brainboxemb/lib.py.cad.cbf/blob/v0.4.0/api/solid/placement/mirror.yml). This is an observed CBF-backend refusal, not yet a demonstrated MitCAD limitation of the intended native extrusion and mirror. CBF's planner converts the sketch hole into a solid cut; [its native probe](https://github.com/brainboxemb/lib.py.cad.cbf/blob/v0.4.0/probes/mirror_steps_mitcad.py) establishes only that Combine cannot be mirrored. Direct native MitCAD 0.98.0 [run 53270027085](https://github.com/brainboxemb/test.cad.cbf/actions/runs/53270027085) passed an annular Extrude Join and Feature Mirror without a Combine (one body, expected and measured volumes 33036.725576 and 34073.451151 mm³). This proves the simplified intended operation is supported. Track the CBF translation problem in [CBF #124](https://github.com/brainboxemb/lib.py.cad.cbf/issues/124); full native clevis verification is still open. [CBF #122](https://github.com/brainboxemb/lib.py.cad.cbf/issues/122) requests Hole placement on a named flat side face.

## Separate controls

The clevis control cuts the pin opening after joining the ear, then includes that cut in the mirror group. The C-bracket control replaces the native Hole only with two coaxial cutting sketches. Both use exactly the same geometry and edit expectations as their originals. These are comparison models, not replacements for the original tests. Both controls passed on both backends, including parameter edits, in [run 53269167386](https://github.com/brainboxemb/test.cad.cbf/actions/runs/53269167386).

## Split Clamp Block

The complete candidate follows catalog [PR #693](https://github.com/brainboxemb/catalog.cad.cbpf/pull/693) at source `43d3852c`. Named outlines replace the original rounded rectangle, circle and slit because CBF's face-pair selector refers to named outline segments rather than original sketch entities. The bore consists of two exact semicircles. All seven fillets retain their specified radii and order; no fixed edge points are used.

The independent catalog volume, bounds, nine parameter edits and original 0.05 mm³ limit are retained. The verifier adds local material checks at the fillets, groove floor and blind holes, and an independent formula for adding or removing a finished rib. Width, height and depth edit reference volumes have not yet been ported. The catalog's [corner discrepancy #694](https://github.com/brainboxemb/catalog.cad.cbpf/issues/694) and its saved rib-count limitation remain unresolved; the candidate is not an accepted model. Both CBF backends must be tested. No refusal is expected or accepted in advance.

Focused run [53301762315](https://github.com/brainboxemb/test.cad.cbf/actions/runs/53301762315) on the pinned CBF commit `eb07861c` ran five cases per backend, one CAD session each. Both backends refused the original clamp. SolidCraft reached the rib-end fillet, then CBF refused the parameter-dependent number of selected edges. MitCAD's CBF translator refused a parameter-dependent count in an added sketch pattern earlier. Neither is an accepted limitation or a native CAD failure demonstrated by this test. Add a separate fixed-three-rib control to determine whether the remaining nominal finishing and original nine dimension edits work. Keep the original variable-count case and its count-edit requirements unchanged.

### Focused results

[Run 53302109381](https://github.com/brainboxemb/test.cad.cbf/actions/runs/53302109381), pinned CBF `eb07861c`, runtime images v0.3.20. Both CAD sessions completed with one start and no recovery.

| Case | SolidCraft | MitCAD |
| --- | --- | --- |
| Original variable count | CBF refuses the rib-end fillet | CBF refuses the variable-count joined sketch pattern |
| Fixed three-rib control | Complete model and all nine edits/restorations execute; independent volume fails | Complete model and all nine edits/restorations execute; independent volume fails |

Both fixed-count models report 1251674.049998 mm³ nominal volume. The independent target is 1251673.978619 mm³, a difference of +0.071379 mm³. Every edited state remains outside the original 0.05 mm³ tolerance. No local material, bounds or edit-execution failure was reported for the control. The results are not a geometry pass; the [catalog geometry decision](https://github.com/brainboxemb/catalog.cad.cbpf/issues/694) remains open. [CBF #125](https://github.com/brainboxemb/lib.py.cad.cbf/issues/125) tracks the original variable-count behavior. The fixed-count control is not a replacement for the original.
