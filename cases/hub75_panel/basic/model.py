"""Original fixed Basic envelope in the upright cabinet frame."""
from cbf import Anchor, Box, Component

with Component("Hub75Panel",color="#242B32") as panel:
    Box(159.7,319.71,14.5,anchor=Anchor.BOTTOM)

model = panel.rotate(x=90).at(y=7.25,z=159.855)
