# Native parameters in primitive and finishing operations

Follow-up to [CBF issue #83](https://github.com/brainboxemb/lib.py.cad.cbf/issues/83).
These models verify dimensions, positions, finishes and native parameter changes.
The checked-in Python files are independent of the mathematical verifier.

[Behave specification](../../features/parameter_primitives.feature) · [Verification](verify.py)

Each scenario edits the existing CAD design at least three times, returning to the
initial state. Volume, bounds and local material are checked separately at each
state. No new CAD session is opened. A circular pattern that keeps its volume
but moves the holes incorrectly must fail.
