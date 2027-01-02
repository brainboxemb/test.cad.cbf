# Original tutorial brackets

The original models retain the catalog geometry and five independent parameter edits, restoring nominal after each edit. The original C-bracket uses a triangular cut for its unequal rear bevel, because CBF v0.4.0 supports equal setbacks only.

## Original model results on v0.4.0

| Model | SolidCraft | MitCAD |
| --- | --- | --- |
| Inclined Clevis Bracket | Pass, including edits | Refused: mirroring a joined shape with a hole of its own |
| Counterbored C-Bracket | Refused: named face for Hole | Same refusal |

[Focused run 53267976313](https://github.com/brainboxemb/test.cad.cbf/actions/runs/53267976313). The clevis refusal matches the documented [mirror limitation](https://github.com/brainboxemb/lib.py.cad.cbf/blob/v0.4.0/api/solid/placement/mirror.yml). [CBF #122](https://github.com/brainboxemb/lib.py.cad.cbf/issues/122) requests Hole placement on a named flat side face.

## Separate controls

The clevis control cuts the pin opening after joining the ear, then includes that cut in the mirror group. The C-bracket control replaces the native Hole only with two coaxial cutting sketches. Both use exactly the same geometry and edit expectations as their originals. These are comparison models, not replacements for the original tests. Results pending.
