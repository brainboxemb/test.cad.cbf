"""Direct dimensions for the scaled stock, with the same circular hole."""
from cbf import Anchor, Box

stock = Box(30, 6, 16, anchor=Anchor.BOTTOM).at(x=7, y=-3, z=2)
model = stock.hole(stock.top, d=3, at=(4, 0))
