# Native parameter changes

Change parameters in the open CAD design, without rebuilding from Python; compare every state, including the return to the start.

[Behave specification](../../features/parameter_edits.feature) · [Independent verification](verify.py)

Upstream issues are linked in each case. Each model is directly loadable CBF Python. The verifier does not import CBF.

## Upstream issues and controls

| Issue | Reproduction | Control |
| --- | --- | --- |
| [#57](https://github.com/brainboxemb/lib.py.cad.cbf/issues/57) | Radius-only rectangle, rotated rectangle, convex/concave outline | All dimensions linked to one size |
| [#58](https://github.com/brainboxemb/lib.py.cad.cbf/issues/58) | Rounded corner after native configuration changes | Solid fillets on the same cross section |
| [#59](https://github.com/brainboxemb/lib.py.cad.cbf/issues/59) | Parameterized arc/line corner | Literal dimensions and solid fillet |
| [#60](https://github.com/brainboxemb/lib.py.cad.cbf/issues/60) | Solid cutter pattern with parameter count | Through-cut feature pattern |
| [#80](https://github.com/brainboxemb/lib.py.cad.cbf/issues/80) | Six and eight holes follow a changed pattern radius | All old and new hole locations checked |
| [#81](https://github.com/brainboxemb/lib.py.cad.cbf/issues/81) | Either ellipse axis crosses the other | Intermediate edit preserving the major axis |
| [#83](https://github.com/brainboxemb/lib.py.cad.cbf/issues/83) | Native changes and return to original geometry | Linked cylinder radius and placement |

The original issue models remain separate files. The expected geometry for #58
and #59 is calculated independently using cross-sectional areas and circular arc
integrals, not copied from the upstream observed volumes. A passing control does
not resolve a failing original model.
