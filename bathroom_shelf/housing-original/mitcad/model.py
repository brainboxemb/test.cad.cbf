"""Complete catalog housing; original section geometry."""
from cbf import (Axis, Box, Component, Cylinder, Dovetail, Edges, Linear, Outline,
                 Parameter, Plane, Rectangle, Rectangular, Sketch, Slot, cadmath)
gap_mm = Parameter(140)
drop_mm = Parameter(120)
bracket_width_mm = Parameter(18)

def polygon(points, radii=None):
    """Draw a closed profile, with radii assigned to its vertices."""
    radii = radii or {}
    path = Outline(*points[0])
    for i, point in enumerate(points[1:], 1):
        path.line_to(*point, radius=radii.get(i))
    path.close(radius=radii.get(0))


def opening(x, z, width, height, thickness):
    """Cut a rounded opening through the complete support thickness."""
    with Sketch(Plane.XZ) as profile:
        Rectangle(width, height, radius=4).at(x=x, y=z)
    return profile.extrude(thickness+2, centered=True)

def cheek():
    """The original 6 mm cheek, guide slot and six patterned windows."""
    thickness = bracket_width_mm/3
    with Sketch(Plane.XZ) as outline:
        polygon([(5,-drop_mm+2),(gap_mm-39,-drop_mm+2),
                 (gap_mm-24,-16),(5,-16)],{1:2})
    plate = outline.extrude(thickness,centered=True)
    with Sketch(Plane.XZ) as profile:
        Slot((17.5**2+70**2)**0.5+8.5,8.5).rotate(cadmath.atan(4)).at(x=gap_mm-47.25,y=-71)
    plate = plate-profile.extrude(thickness+2,centered=True)
    cutter = opening(24,-100,16,18,thickness)
    return (plate-cutter).pattern(cutter,Rectangular(2,3,x=32,z=32))


def bevel_wall(plate):
    """Two original 1 mm corner reliefs at the wall contact."""
    for z, direction in ((-16,-1),(-drop_mm+2,1)):
        with Sketch(Plane.XZ) as profile:
            polygon([(5,z),(6,z),(5,z+direction)])
        plate = plate-profile.extrude(8*bracket_width_mm/3+4,centered=True)
    return plate

def build_housing():
    """Original B1 wall bridge and three short keys, then wall pad recesses."""
    plate = cheek()
    thickness = bracket_width_mm/3
    space = 2*thickness+0.6
    mating = thickness/2+space
    plate = plate+Box(5,space+0.5,drop_mm-18).at(
        x=7.5,y=thickness/2+(space-0.5)/2,z=(-drop_mm+2-16)/2)
    for z in (-108,-76,-44):
        with Sketch(Plane.XY.offset(z)) as profile:
            polygon([(7.3,mating-0.5),(9.7,mating-0.5),(9.7,mating),
                     (10.6,mating+3),(6.4,mating+3),(7.3,mating)],{3:0.35,4:0.35})
        key = profile.extrude(22)
        plate = plate+key
    plate = bevel_wall(plate)
    pocket = Cylinder(d=8.4,h=1.5,axis=Axis.X).at(x=5.25,y=thickness+0.3,z=-100)
    return (plate-pocket).pattern(pocket,Linear(3,z=32))

model = build_housing()
