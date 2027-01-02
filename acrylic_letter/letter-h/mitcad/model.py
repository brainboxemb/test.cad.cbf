"""The catalog's DejaVu Sans Bold H, capital height 60 mm, thickness 3 mm."""
from cbf import Plane, Sketch, Text

with Sketch(Plane.XY.offset(13)) as profile:
    Text("H", height=60, font="DejaVu Sans", bold=True).rotate(90)

model = profile.extrude(3)
