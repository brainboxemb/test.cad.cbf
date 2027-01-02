"""The same scaling after drilling must also scale the hole."""
from cbf import Anchor, Box

stock = Box(20, 12, 8, anchor=Anchor.BOTTOM).at(x=7, y=-3, z=2)
drilled = stock.hole(stock.top, d=3, at=(4, 0))
model = drilled.scale(x=1.5, y=0.5, z=2)
