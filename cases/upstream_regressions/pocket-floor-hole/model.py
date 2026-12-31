"""Original CBF issue #90: drill from the surviving pocket floor."""
from cbf import Anchor, Box

plate = Box(16, 30, 6, anchor=Anchor.TOP)
pocket = Box(16, 12, 2, anchor=Anchor.TOP)
model = (plate - pocket).hole(pocket.bottom, d=3)
