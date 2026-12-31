"""Independent HUB75 panel reconstruction from the corrected v2 dimensions.

Use a ruled four-sided loft rather than CBF's native tapered primitive;
all bores are independent cylinders in the original chronological order.
"""
from math import sqrt

import cadquery as cq

W,H,D,F=159.7,319.71,14.5,2
V=cq.Vector


def box(w,h,d,x=0,y=0,z=0):
    """Make a rectangle-based solid, centered in XY and starting at z."""
    return cq.Solid.makeBox(w,h,d,V(x-w/2,y-h/2,z))


def cyl(d,h,x,y,z):
    """Make an upward cylinder from a measured source station."""
    return cq.Solid.makeCylinder(d/2,h,V(x,y,z))


def wire(points,z=0):
    """Make a closed XY polygon at the given level."""
    return cq.Workplane("XY",origin=(0,0,z)).polyline(points).close().val()


def prism(points,z,height):
    """Extrude a printed mark or other polygon along Z."""
    return cq.Solid.extrudeLinear(wire(points,z),[],V(0,0,height))


def bay(bottom,top):
    """Reconstruct the source's notched bay and four quarter-circle corners."""
    r=5*W/160
    inner=W/2-12.5*0.998125
    t=inner-r
    n=15*W/160
    d=3*H/320
    q=r/sqrt(2)
    p=(cq.Workplane("XY",origin=(0,0,D)).moveTo(-t,bottom)
       .lineTo(-n-d,bottom).lineTo(-n,bottom-d).lineTo(n,bottom-d)
       .lineTo(n+d,bottom).lineTo(t,bottom)
       .threePointArc((t+q,bottom+r-q),(inner,bottom+r))
       .lineTo(inner,top-r).threePointArc((t+q,top-r+q),(t,top))
       .lineTo(n+d,top).lineTo(n,top+d).lineTo(-n,top+d)
       .lineTo(-n-d,top).lineTo(-t,top)
       .threePointArc((-t-q,top-r+q),(-inner,top-r))
       .lineTo(-inner,bottom+r).threePointArc((-t-q,bottom+r-q),(-t,bottom)).close())
    return p.extrude(F-D).val()


def housing():
    """Rebuild the housing with the source order of overlapping supports."""
    lower=box(W,H,F)
    a=cq.Workplane("XY",origin=(0,0,F)).rect(W,H).val()
    b=cq.Workplane("XY",origin=(0,0,D)).rect(W-2.5,H-2.5).val()
    body=lower.fuse(cq.Solid.makeLoft([a,b],True)).clean()
    end=10.75*0.999094
    bar=10*0.999094
    half=H/2
    for bottom,top in ((-half+end,-half/2-bar),(-half/2+bar,-bar),
                       (bar,half/2-bar),(half/2+bar,half-end)):
        body=body.cut(bay(bottom,top)).clean()
    mounts=[(x,y) for x in (-72,72) for y in (-152,0,152)]
    for x,y in mounts:
        body=body.cut(cyl(10,.8,x,y,13.7)).fuse(cyl(8.5,13,x,y,2)).clean()
    for x,y in ((-72,-141),(72,-141),(72,11),(-72,-11),(-72,141),(72,141)):
        body=body.fuse(cyl(14,12.5,x,y,2)).cut(cyl(10,2.5,x,y,12)).cut(cyl(2.5,10,x,y,2)).clean()
    for x,y in ((75,110),(-75,-110)):
        body=body.fuse(cyl(3,3,x,y,14.5)).clean()
    for x,y in mounts:
        body=body.cut(cyl(3,13,x,y,2)).clean()
    for sign in (-1,1):
        pts=[(sign*W/2,2),(sign*(W/2-1.25),14.5),(sign*(W/2+5),14.5),(sign*(W/2+5),2)]
        tool=cq.Workplane("XZ",origin=(0,H/2+1,0)).polyline(pts).close().extrude(H+2).val()
        body=body.cut(tool).clean()
    return body


def basic():
    """Retain the original upright clearance envelope, not the local XY pose."""
    return box(W,H,D).rotate((0,0,0),(1,0,0),90).translate((0,7.25,159.855))


def detailed():
    """Build the eight independently placed original solids."""
    parts={"Housing":housing()}
    for label,y in (("Data lower",-113.5),("Data upper",113.5)):
        parts[label]=box(27.9,9.5,10.64,y=y,z=2.63).cut(box(21.762,5.89,.8,y=y,z=12.87)).clean()
    parts["Power"]=box(13,20,7,x=W*(.5-53/160),y=H*(128/320-.5),z=3)
    low=(10.75*.999094+H/4-10*.999094)/2-H/2
    right=W/2-12.5*.998125-21
    down=[(-1.68,7.56),(1.68,7.56),(1.68,-2.1),(4.2,-2.1),(0,-7.56),(-4.2,-2.1),(-1.68,-2.1)]
    arrow=[(-9,-2),(-9,2),(2.5,2),(2.5,5),(9,0),(2.5,-5),(2.5,-2)]
    for name,p,x,y in (("Down upper",down,-38,113.5),("Down lower",down,-38,low),
                       ("Right upper",arrow,right,H/8),("Right lower",arrow,right,low)):
        parts[name]=prism([(x+a,y+b) for a,b in p],2,.1)
    return parts
