"""A ring corrected for printer error, with editable nominal dimensions."""
from cbf import Anchor, Compensation, Cylinder, Parameter, grow, shrink

outer = Parameter(20)
inner = Parameter(10)
height = Parameter(10)
printer = Compensation(0.1, relative=0.005, minimum=0.15, maximum=0.3)
stock = Cylinder(d=shrink(outer, printer), h=shrink(height, printer, sides=1),
                 anchor=Anchor.BOTTOM)
model = stock - Cylinder(d=grow(inner, printer), h=40)
