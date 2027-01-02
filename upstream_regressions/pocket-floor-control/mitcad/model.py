"""Drill the same bore before removing the pocket."""
from cbf import Anchor, Box

plate = Box(16, 30, 6, anchor=Anchor.TOP)
pocket = Box(16, 12, 2, anchor=Anchor.TOP)
model = plate.hole(plate.top, d=3) - pocket
