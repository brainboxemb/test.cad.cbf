# Independent Acrylic Letter Clamp calculations

The four scripts below are exact copies from the [original CBPF catalog](https://github.com/brainboxemb/catalog.cad.cbpf/tree/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/components/acrylic_letter_clamp/verify/reference). The catalog is unchanged. The source commit and original Git blob of each script are recorded in [reference_sources.json](../../reference_sources.json).

| Script | Scope |
| --- | --- |
| [rounded_clamp_reference.py](rounded_clamp_reference.py) | Current Top Dovetail: lofted reference sockets and keys, count/ratio/land edits, per-part geometry and sampled insertion. |
| [side_dovetail_reference.py](side_dovetail_reference.py) | Side Dovetail: historical and current frame/jaw rounds, extension/radius edits, continuous longitudinal envelope and sampled positions. |
| [inward_jaw_reference.py](inward_jaw_reference.py) | Current Vertical Side Dovetail: rounded rail, bridge, jaw, wall/radius/clearance edits, sampled insertion, envelopes and retention stops. |
| [transverse_dovetail_reference.py](transverse_dovetail_reference.py) | Earlier transverse design and its insertion checks, retained as historical reference, not the current inward-jaw target. |

## Run the calculations

Use the separate [reference environment](../../../docs/reference_calculations.md), including DejaVu Sans Bold installed at the path required by the original scripts. From the repository root:

```sh
python cases/acrylic_letter/reference/rounded_clamp_reference.py
python cases/acrylic_letter/reference/side_dovetail_reference.py
python cases/acrylic_letter/reference/inward_jaw_reference.py
```

For the older transverse design, run its script in the same way. Scripts
print volumes and bounds and assert their geometric checks. They do not
change CBF models. Store console output under build/reference/ if needed.

[../verify.py](../verify.py) holds the current expected values. The actual
CBF-exported STEP geometry is separately checked by
[verification/assembly.py](../../../verification/assembly.py) and
[verification/motion.py](../../../verification/motion.py); the native file
checks are in [verification/native_structure.py](../../../verification/native_structure.py).
The reference calculations do not establish that either CBF backend passes.
