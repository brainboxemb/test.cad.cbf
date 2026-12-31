# Public CBF API coverage review

This is a review of the external CAD tests, not the CBF library's own unit and
integration coverage. Source: [the pinned API YAML files](https://github.com/brainboxemb/lib.py.cad.cbf/tree/912e46662046f0413c5a951251a4fc89e9fc38a9/api).
There are 112 YAML definitions at this revision: 35 solid, 28 sketch,
16 parameter, 11 component, 8 geometry, 2 helpers and 12 Forge.
An API definition can contain several behaviors; a case count or a rule
tag does not prove that every parameter or error condition has been tested.

| API area | Explicit external evidence | Remaining coverage / next work |
| --- | --- | --- |
| Box, cylinder, cone, sphere, torus, tapered box | [Parameter primitives](../cases/parameter_primitives/README.md), spatial booleans and practical parts | Other axes, anchors and combined native edits. |
| Solid join, cut, intersect, split | Combining, combining_3d and split families verify occupied cells, volumes and bounds | Curved/complex disjoint operands, explicit refusal cases. |
| Fillet, chamfer, Edges.along/around/between, face, this | Selective edge finishing, merged/clipped faces, named sketch faces, Corner Bracket | Generated-edge selector #78 unavailable, tangent-chain-specific checks, coincident/touching face behavior. |
| Shell, inside faces, hole after shell | Shell family on joined blocks; separate composite models | Inside face selectors on a single hollow solid, wall break-through, multi-open and closed shells; do not assume combined inside API exists. |
| Hole, Counterbore | HUB75 native hole control, blind hole parameter test, upstream pocket-floor case #90 | Dedicated editable counterbore, countersink and drill point in api_geometry; native thread and named head limitations remain. |
| Scale, move, at, rotate, mirror, copy | Clipped/pattern/edge placements, assembly transforms, mirror plane edits, Guide Square #77 | api_geometry tests anisotropic scale order and anchored hole placement; uniform/linked scale and direct copy semantics need explicit cases. |
| Solid patterns / Linear / Rectangular / Circular | Through patterns, native feature chains, circular solid and sketch edit cases | Layout extent/within, count/skip boundary, nested sketch refusal and asymmetric sketch mirror. |
| Sketch Circle, Ellipse, Rectangle, Outline | Named faces, through patterns, native edit families | Direct regular polygon (odd/even and orientation), sketch cut/intersect combinations, outline arc and line-by boundary cases. |
| Slot | Bathroom shelf and worktop models | Direct Slot length/width edits and rotated placement; arc slots unavailable #69. |
| Text and Align | Acrylic Letter H (DejaVu Sans bold) and complete assemblies | Default Liberation Sans with enclosed letters, alignment, copied glyph holes, unsupported font and mirror refusals. Do not equate one glyph with text coverage. |
| Extrude, revolve, loft | Parameter primitives, composite models, Corner Bracket and dovetail models | Named loft wall after subsequent booleans, other loft shapes, negative/centered extents, revolve angle. |
| Parameter, Type, cadmath and configurations | Native edit and primitive families, original configuration cases #58/#97/#100 | More count/ratio/angle boundary edits, formula combinations, import-linked parameters, clear rejection of unsupported links. |
| Component, component class, placement, copy | Acrylic and HUB75 native document checks, multi-solid assemblies | Explicit component copy and imported/reused definitions; component tool operations are an open request #72. |
| Dovetail rail/groove | Bathroom shelf and Guide Rail Square | Independent compensation/lead/entry variations, taper combinations and limits. |
| Compensation, grow, shrink | New api_geometry ring verifies two-sided diameters and one-sided height with both clamps | Dovetail-specific correction, negative compensation, parameterized correction settings. |
| Material, Materials | Catalog components assign appearance; geometric tests do not test appearance | Native component-level color/material persistence, backend differences and rejected options. |
| Forge build, load_model, measure, save, picture | Harness and native reopen tests | File discovery, import order, malformed inputs and independent save/load contract; focus on the library's non-CAD tests unless a real-engine distinction matters. |
| Helpers, geometry enums | Used by models; no dedicated external behavior claim | Pure calculation and enum validation belong primarily in CBF unit tests. |

## Selected work

1. Reproduce current upstream defects with small independent cases (#90 and
   #97 are now verified; see [results](../cases/upstream_regressions/README.md)).
2. Isolate native hole head and point behavior, scale order and printer
   compensation in [api_geometry](../cases/api_geometry/README.md). Check
   native edits and full geometry; no new catalog parts needed.
3. Next, isolate default text, odd/even regular polygons, shell inside faces
   and native copy/pattern layout bounds. Use analytic or independently sourced
   glyph geometry; do not use CBF outputs as reference expectations.
4. Keep unsupported features visible in the [capability inventory](../verification/capabilities.json).
   Add a real reproducer only when an independently checkable outcome is
   useful. Use both CAD engines for new behavior and one engine for diagnosis.

This table is a manual review by API area, not an exhaustive rule-by-rule
coverage measurement. Revisit it when the CBF pin changes. The test selection
framework remains unchanged; only the affected cases and direct comparison
partners need CAD for a new PR.
