"""One bolt feature chain: through bore, counterbore and entry chamfer."""
from cbf import Circular, Cylinder, Edges, Parameter, Type

bolt_count = Parameter(4, Type.COUNT)
deck = Cylinder(d=100, h=16)
hub = Cylinder(d=44, h=12).move(z=14)
flange = deck + hub - Cylinder(d=24, h=40).move(z=6)

bolt = Cylinder(d=6, h=30).move(x=35)
counter = Cylinder(d=12, h=10).move(x=35, z=8)
drilled = flange - bolt
stepped = drilled - counter
finished = stepped.chamfer(1, Edges.between(deck.top, counter.side))
model = finished.pattern([bolt, counter, finished], Circular(bolt_count))
