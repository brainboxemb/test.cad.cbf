# Practical composite models

The small operation tests are retained. This family adds distinct practical parts whose success depends on several operations working together. Each model is checked against an independent geometry calculation and points at functional interfaces.

The flange, vent plate, mounting link, enclosure and bracket are adaptations of the [CBPF catalog](https://github.com/brainboxemb/catalog.cad.cbpf/tree/main/models/basic), not exact ports. The duct and fixture are new tests. The enclosure deliberately uses ordinary geometry rather than assuming that CBPF's plastic-feature API exists in CBF; the fixture tests linked component placement, not native joints. Feature history and saved design editability remain separate checks.

[Behave specification](../../features/composite_models.feature) · [Verification](verify.py)
