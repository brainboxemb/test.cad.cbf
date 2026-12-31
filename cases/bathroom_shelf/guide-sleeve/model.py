"""Original guide sleeve, in its installed Y-axis frame."""
from cbf import Axis, Cylinder, Outline, Parameter, Plane, Sketch

sleeve_length_mm = Parameter(6.6)

def hexagon(flats):
    """Draw a regular hexagon with horizontal flats in the XZ sketch."""
    r = flats / 3**0.5
    points = [(r,0),(r/2,flats/2),(-r/2,flats/2),
              (-r,0),(-r/2,-flats/2),(r/2,-flats/2)]
    path = Outline(*points[0])
    for point in points[1:]:
        path.line_to(*point)
    path.close()


def build_bolt():
    """M4 x 35 socket head screw, with the original thread-free envelope."""
    head = Cylinder(d=7,h=4,axis=Axis.Y).at(y=-2)
    shaft = Cylinder(d=4,h=35.5,axis=Axis.Y).at(y=17.25)
    with Sketch(Plane.XZ) as socket:
        hexagon(3)
    return head+shaft-socket.extrude(3,centered=True).move(y=-3)


def ring(diameter,length):
    """Through-bored guide sleeve or washer along Y."""
    blank = Cylinder(d=diameter,h=length,axis=Axis.Y)
    bore = Cylinder(d=4.3,h=length+2,axis=Axis.Y)
    return blank-bore


def build_nut():
    """Original hexagonal M4 locknut envelope without threads."""
    with Sketch(Plane.XZ) as profile:
        hexagon(7)
    return profile.extrude(5,centered=True)-Cylinder(d=4.3,h=7,axis=Axis.Y)


model = ring(8,sleeve_length_mm)
