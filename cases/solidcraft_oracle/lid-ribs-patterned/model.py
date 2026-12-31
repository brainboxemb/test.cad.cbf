"""Upstream SolidCraft regression: lid ribs patterned."""
from cbf import Anchor, Axis, Box, Edges, Linear, Parameter, Plane, Rectangle, Sketch

rib_height_mm = Parameter(11.7)

def box(x,y,z,length,width,height):
    """Make a box at the lower corner used in the original regression."""
    return Box(length,width,height,anchor=Anchor.BOTTOM).at(
        x=x+length/2,y=y+width/2,z=z)

stock = box(100,0,0,76.8,89.3,2.4)
lid = stock.fillet(3,Edges.along(Axis.Z,of=stock))
with Sketch(Plane.XY.offset(2.4)) as skirt:
    Rectangle(71.5,84).at(x=138.4,y=44.65)
    Rectangle(68.5,81).at(x=138.4,y=44.65)
lid = lid+skirt.extrude(3)
lid = lid-box(104.4,5.4,-1,68,61,8)
lid = lid-box(116.4,72,-1,44,10,8)
lid = lid-box(127.4,84,2.4,22,6,4)
left = box(102.8,14,2.4,1.6,6,rib_height_mm)
lid = (lid+left).pattern(left,Linear(2,y=34))
right = box(172.4,14,2.4,1.6,6,rib_height_mm)
model = (lid+right).pattern(right,Linear(2,y=34))
