# Split and cut disconnected pieces

Cut a plate into two disconnected legs and split it again. The same holes and optional chamfers must survive either operation order.

CBF references: SPLIT-01, SPLIT-02, CUT-04.

[Behave specification](../../features/split.feature) · [Independent verification](verify.py)

Each subfolder contains a directly loadable CBF model. The verifier calculates expected geometry without importing CBF or reading model code.
