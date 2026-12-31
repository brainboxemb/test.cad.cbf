# Upstream SolidCraft test inputs

Original source files from [tangency-labs/solidcraft](https://github.com/tangency-labs/solidcraft/tree/90264cb2467e117663a5d322ad27c3f5b7319b68) are retained byte for byte, under the MIT license (one of upstream's two offered licenses), with immutable source blobs. The original expected JSON for oracle 38 is analytic; 42 and 34 were independently generated in FreeCAD. Issue 616 historical JSON records actual CAD output, not an independent target.

The analytic equations in ../verify.py calculate the union of coincident cylinders, union of circular hole sections via exposed arc integration, the offset octagon's top fillet and exact rounded lid with overlapping ribs. For issue 616 the exact calculation is 7055.614401 mm³; historical output is 7055.602228 mm³ (difference 0.012173 mm³). The mathematical target is retained rather than copying the historical deviation. The tests use the same 0.05 mm³ absolute tolerance as other complex model cases in this repository.

The source-byte and analytic unit checks run with the normal infrastructure tests. Neither uses CBF. To run just these CAD cases use the Test workflow selection `solidcraft_oracle` with both backends.

## Independent CAD replay

Run from the root with CadQuery 2.8.0 installed in the separate reference
environment:

```sh
python -m cases.solidcraft_oracle.reference.replay
```

The replay writes eight STEP solids and results.json under
build/reference/solidcraft_oracle. It checks all four original and four
changed dimensions against the analytic equations. The local run passed
all eight states and 2854 material classifications. The overlapping holes
include exact tangent contacts; OCP's local classifier can misclassify
a ray through their tangent vertices even when volume is exact. The
sampling coordinates are deliberately off-axis. No reference geometry is
moved, and no tolerance is increased.

For the final [native run 52977391875](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52977391875),
both directional material differences were independently measured using
OCP 7.9.3.1 for all 48 exported solids, including the two edit states
per case. All were zero. To reproduce using the shared comparison helper
and independently generated reference STEP files:

```sh
python -m cases.solidcraft_oracle.reference.compare_exports --results /path/to/extracted/artifacts
```

The wrapper uses the same STEP material comparison routine as the normal
report. The recorded local comparison used direct OCP cuts; the wrapper
has not yet been executed against that archive.
