# 3D boolean combinations

Partition all three axes at box boundaries. Check the center of every rectangular cell, not just total volume.

CBF references: JOIN, CUT-01, CUT-02, CUT-03, CUT-04, INTER.

[Behave specification](../../features/combining_3d.feature) · [Independent verification](verify.py)

Each subfolder contains a directly loadable CBF model. The verifier calculates expected geometry without importing CBF or reading model code.
