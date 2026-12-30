# Track faces through topology changes

Three tops merge; a slot may then split the top. Check the full perimeter of every surviving piece and unchanged material.

CBF references: EDGE-02, EDGE-05.

[Behave specification](../../features/topology.feature) · [Independent verification](verify.py)

Each subfolder contains a directly loadable CBF model. The verifier calculates expected geometry without importing CBF or reading model code.
