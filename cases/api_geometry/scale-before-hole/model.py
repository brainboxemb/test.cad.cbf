"""Scale about a moved bottom anchor, then drill an unscaled native hole."""
from cbf import Anchor, Box

stock = Box(20, 12, 8, anchor=Anchor.BOTTOM).at(x=7, y=-3, z=2)
stock = stock.scale(x=1.5, y=0.5, z=2)
model = stock.hole(stock.top, d=3, at=(4, 0))
