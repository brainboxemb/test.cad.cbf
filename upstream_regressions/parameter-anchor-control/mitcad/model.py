"""Same box with a directly edited native parameter rather than configurations."""
from cbf import Anchor, Box, Parameter

guide = Parameter(6)
model = Box(10, guide + 1 - 2.3, 5, anchor=Anchor.FRONT_BOTTOM).at(y=2.3)
