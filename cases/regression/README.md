# Port earlier CAD regressions

Port circular bores, composite cutters and joined roots from CBPF, plus refusal of a removed face. The migration document lists differences.

CBF references: EDGE-01, EDGE-04, PATTERN-03.

[Behave specification](../../features/regression.feature) · [Independent verification](verify.py)

Each subfolder contains a directly loadable CBF model. The verifier calculates expected geometry without importing CBF or reading model code.
