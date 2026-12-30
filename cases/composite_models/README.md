# Practical composite models

The small operation tests are retained. This family adds distinct practical parts whose success depends on several operations working together. Each model is checked against an independent geometry calculation and points at functional interfaces.

The flange, vent plate, mounting link, enclosure and bracket are adaptations of the [CBPF catalog](https://github.com/brainboxemb/catalog.cad.cbpf/tree/main/models/basic), not exact ports. The duct and fixture are new tests. The enclosure deliberately uses ordinary geometry rather than assuming that CBPF's plastic-feature API exists in CBF; the fixture tests linked component placement, not native joints. Feature history and saved design editability remain separate checks.

[Behave specification](../../features/composite_models.feature) · [Verification](verify.py)

## Additional workshop and mechanical models

- MFT straight coupler: beveled L-section, four teardrop-like arc-and-roof openings, native wall thickness changes.
- MFT corner support: open frame with two windows, separate rail seats, transverse bores and selected window-rim finishing.
- MFT frame assembly: nested groups, a repeated asymmetric T-slot rail turned by 180 degrees, cross supports and a drilled top.
- Cross-drilled manifold: intersecting cylindrical passages, stepped mounting bores and sequential chamfers.

The MFT models are reduced engineering adaptations of the CBPF assembly, not full production model ports. The verifier uses analytic cross sections, circle/cylinder overlap volumes and instance-local material checks. No fit or load rating is claimed.
