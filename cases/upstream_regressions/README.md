# Upstream CBF issue reproductions

These small models use the public CBF API at the pinned revision. The original issue examples remain unchanged; each control isolates one operation without replacing the original test.

| Issue | Original case | Control |
| --- | --- | --- |
| [#90](https://github.com/brainboxemb/lib.py.cad.cbf/issues/90) | Drill from the floor of a cut pocket | Drill from the original top before cutting the pocket |
| [#97](https://github.com/brainboxemb/lib.py.cad.cbf/issues/97) | Switch configurations of a box with a fixed front anchor | Edit the same native guide parameter directly |

The independent pocket volume is 16 × 30 × 6 − 16 × 12 × 2 − π × 1.5² × 4 = 2467.725666 mm³. Probe points on either side of the bore and pocket distinguish a through hole from an unchanged or misplaced hole.

The anchored box has volume 50 × (guide + 1 − 2.3) mm³, front y=2.3, rear y=guide+1 and z=0..5. Medium (guide=6) has volume 235 mm³; Small (guide=4) has volume 135 mm³. The front must not move when changing size. Both native change routes repeat the Small/Medium cycle twice. No CBF import is used in the verifier.

Run only these models with `selection=upstream_regressions` and `backend=both` in the Test workflow. [Targeted run 52988451631](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52988451631) confirms all four cases on SolidCraft and both controls on MitCAD. MitCAD refuses the original pocket-floor hole (#90) and invariant configuration (#97). All five available STEP comparisons have zero material difference; three MitCAD comparisons are blocked by missing original-case exports. The two failures remain ordinary failures.


## CBF v0.3.1

[Full run 53120340558](https://github.com/brainboxemb/test.cad.cbf/actions/runs/53120340558)
confirms the configuration-anchor repair (#97) in MitCAD. Both Small/Medium
cycles pass the original volume, bounds and material checks. The original/control
and return-to-start STEP comparisons are equal on both CAD engines, with zero
directional material difference. The pocket-floor hole (#90) still fails in
MitCAD; its control passes. No expectation or tolerance was changed.
