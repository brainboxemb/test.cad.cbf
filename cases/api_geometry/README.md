# Targeted public API geometry

The existing catalog tests already exercise a large number of combined shapes.
This family isolates three remaining areas so the behavior can be diagnosed
without opening a large assembly.

- Native countersink, counterbore and blind drill-point holes: two off-center
  bores, independent diameter/depth/angle changes and a return to the start.
  The verifier integrates cylinders and conical frusta and samples both hole
  locations at several depths. It does not derive expected sizes from CAD.
- Anisotropic scale: move a bottom-anchored box, then scale it. Drilling before
  scale must yield an elliptical bore whose center moves about the anchor;
  drilling afterwards must retain a circular hole. The latter is compared
  with a directly dimensioned box.
- Printer compensation: independently bound fixed plus relative correction
  per side; apply it to outer and inner diameters and a one-sided height.
  Edit nominal dimensions through both compensation limits and return.

No thread-form equality is asserted (the documented unmodeled M6 bore differs
between programs). Native history verification of the new hole variants and
physical print fit remain separate questions.

## Verification

[Targeted run 52989898988](https://github.com/brainboxemb/test.cad.cbf/actions/runs/52989898988): all seven scenarios pass on SolidCraft and MitCAD, including 24 native parameter edits per engine. All ten new independent STEP comparisons report equal geometry (zero directional differences). The two failures in the combined selection reproduce the previously documented MitCAD issues #90 and #97; they are not failures of this family.
