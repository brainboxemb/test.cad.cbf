"""Fixed measured HUB75 panel, detailed-native-holes construction."""
from math import atan, degrees, sqrt

from cbf import (Anchor, Box, Component, Counterbore, Cylinder, Outline,
                 Plane, Sketch, TaperedBox, this)

WIDTH = 159.7
HEIGHT = 319.71
DEPTH = 14.5
FRONT = 2
INSET = 1.25
SIDE_SCALE = 0.998125
END_SCALE = 0.999094
MOUNTS = [(x,y) for x in (-72,72) for y in (-152,0,152)]
BOSSES = [(-72,-141),(72,-141),(72,11),(-72,-11),(-72,141),(72,141)]


def cylinder(d,h,x,y,z):
    """Cylinder with its lower end at the measured panel datum."""
    return Cylinder(d=d,h=h,anchor=Anchor.BOTTOM).at(x=x,y=y,z=z)


def polygon(points):
    """Draw a closed measured outline inside the current sketch."""
    path = Outline(*points[0])
    for point in points[1:]:
        path.line_to(*point)
    path.close()


def bay(bottom,top):
    """One exact electronics bay with four arcs and two central notches."""
    radius = 5*WIDTH/160
    inner = WIDTH/2-12.5*SIDE_SCALE
    t = inner-radius
    n = 15*WIDTH/160
    d = 3*HEIGHT/320
    q = radius/sqrt(2)
    (Outline(-t,bottom).line_to(-n-d,bottom).line_to(-n,bottom-d)
     .line_to(n,bottom-d).line_to(n+d,bottom).line_to(t,bottom)
     .arc_to(inner,bottom+radius,through=(t+q,bottom+radius-q))
     .line_to(inner,top-radius).arc_to(t,top,through=(t+q,top-radius+q))
     .line_to(n+d,top).line_to(n,top+d).line_to(-n,top+d)
     .line_to(-n-d,top).line_to(-t,top)
     .arc_to(-inner,top-radius,through=(-t-q,top-radius+q))
     .line_to(-inner,bottom+radius)
     .arc_to(-t,bottom,through=(-t-q,bottom+radius-q)).close())


def build_housing():
    """Preserve the original relief, join, recess and drill order."""
    front = Box(WIDTH,HEIGHT,FRONT,anchor=Anchor.BOTTOM)
    upper = Box(WIDTH,HEIGHT,DEPTH-FRONT,anchor=Anchor.BOTTOM)
    upper = upper.draft(degrees(atan(INSET/(DEPTH-FRONT))),this.side,
                        fixed=this.bottom).move(z=FRONT)
    body = front+upper
    end = 10.75*END_SCALE
    bar = 10*END_SCALE
    half = HEIGHT/2
    with Sketch(Plane.XY.offset(DEPTH)) as bays:
        for bottom,top in ((-half+end,-half/2-bar),(-half/2+bar,-bar),
                           (bar,half/2-bar),(half/2+bar,half-end)):
            bay(bottom,top)
    body = body-bays.extrude(FRONT-DEPTH)
    tubes = []
    for x,y in MOUNTS:
        body = body.hole(upper.top,d=10,at=(x,y),depth=0.8)
        tube = cylinder(8.5,13,x,y,FRONT)
        body = body+tube
        tubes.append(tube)
    for x,y in BOSSES:
        boss = cylinder(14,12.5,x,y,FRONT)
        body = body+boss
        body = body.hole(boss.top,d=2.5,depth=12.5,head=Counterbore(10,depth=2.5))
    for x,y in ((75,110),(-75,-110)):
        body = body+cylinder(3,3,x,y,DEPTH)
    for tube in tubes:
        body = body.hole(tube.top,d=3,depth=13)
    # Retain the source's side trims after all overlapping supports.
    for sign in (-1,1):
        with Sketch(Plane.XZ) as trim:
            polygon([(sign*WIDTH/2,FRONT),(sign*(WIDTH/2-INSET),DEPTH),
                     (sign*(WIDTH/2+5),DEPTH),(sign*(WIDTH/2+5),FRONT)])
        body = body-trim.extrude(HEIGHT+2,centered=True)
    return body


def add_details():
    """Three separate connector envelopes and four printed direction marks."""
    for y in (-113.5,113.5):
        connector = Box(27.9,9.5,10.64,anchor=Anchor.BOTTOM).at(y=y,z=2.63)
        recess = Box(21.762,5.89,0.8,anchor=Anchor.BOTTOM).at(y=y,z=12.87)
        connector-recess
    Box(13,20,7,anchor=Anchor.BOTTOM).at(
        x=WIDTH*(0.5-53/160),y=HEIGHT*(128/320-0.5),z=3)
    low = (10.75*END_SCALE+HEIGHT/4-10*END_SCALE)/2-HEIGHT/2
    right = WIDTH/2-12.5*SIDE_SCALE-21
    down = [(-1.68,7.56),(1.68,7.56),(1.68,-2.1),(4.2,-2.1),
            (0,-7.56),(-4.2,-2.1),(-1.68,-2.1)]
    arrow = [(-9,-2),(-9,2),(2.5,2),(2.5,5),(9,0),(2.5,-5),(2.5,-2)]
    for points,x,y in ((down,-38,113.5),(down,-38,low),
                       (arrow,right,HEIGHT/8),(arrow,right,low)):
        with Sketch(Plane.XY.offset(FRONT)) as mark:
            polygon([(a+x,b+y) for a,b in points])
        mark.extrude(0.1)

with Component("Hub75Panel",color="#B8B8B8") as model:
    build_housing()
    add_details()
