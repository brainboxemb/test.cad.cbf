"""Independent construction of the complete printed shelf parts in CadQuery 2.8.

The original sections come from the catalog dimensions. For the API design
candidate, offset flank lines geometrically and round the corners in the
section. Trim construction material below the interface before use.
"""
from math import atan, atan2, degrees, hypot, sin, sqrt, tan

import cadquery as cq


def prism(plane, points, radii, length, origin=(0,0,0), centered=False):
    """Extrude a polygon with selected independently rounded vertices."""
    wp = cq.Workplane(plane,origin=origin)
    wire = wp.polyline(points).close().val()
    for radius in sorted(set(radii.values())):
        targets = [points[i] for i,v in radii.items() if v==radius]
        vertices = [v for v in wire.Vertices()
                    if any((v.Center()-wp.plane.toWorldCoords(p)).Length<1e-6 for p in targets)]
        assert len(vertices)==len(targets)
        wire = wire.fillet2D(radius,vertices)
    direction = wp.plane.zDir
    if centered:
        wire = wire.translate(direction*(-length/2))
    return cq.Solid.extrudeLinear(wire,[],direction*length)


def rounded_rectangle(plane,x,y,w,h,r,length,origin=(0,0,0),centered=False):
    """Four equal planar corner rounds, then a straight extrusion."""
    return prism(plane,[(x-w/2,y-h/2),(x+w/2,y-h/2),(x+w/2,y+h/2),(x-w/2,y+h/2)],
                 {i:r for i in range(4)},length,origin,centered)


def section(kind, width=12,height=3.1,lip=0.6,clearance=0.3,radius=0.2):
    """Positive-height section of the original or normal-offset tray joint."""
    root,wide = width/2-(height-lip),width/2
    if kind=="original-rail":
        return [(-root,-0.5),(root,-0.5),(root,0),(wide,height-lip),
                (wide,height),(-wide,height),(-wide,height-lip),(-root,0)],{4:radius,5:radius}
    if kind=="original-groove":
        root+=clearance
        wide+=clearance
        return [(-root,-0.5),(root,-0.5),(root,0),(wide,height-lip),
                (wide,height+clearance),(-wide,height+clearance),
                (-wide,height-lip),(-root,0)],{}
    c=clearance if kind=="api-groove" else 0
    # Intersect the normal-offset 45-degree flank and the offset vertical tip wall.
    root+=sqrt(2)*c
    wide+=c
    shoulder=wide-root
    # A temporary lower flange creates the concave foot rounds. Trim it off
    # after extrusion: the rail itself starts at the interface, not below it.
    extra=radius*(1+sqrt(2))+1
    points=[(-root-extra,-0.5),(root+extra,-0.5),(root+extra,0),(root,0),
            (wide,shoulder),(wide,height+c),(-wide,height+c),(-wide,shoulder),
            (-root,0),(-root-extra,0)]
    return points,{3:radius,4:radius+c,5:radius+c,6:radius+c,7:radius+c,8:radius}


def rail_tool(kind,length,start,**params):
    """Extrude the tray rail/groove; remove the temporary flange for API shapes."""
    points,radii=section(kind,**params)
    shape=prism("YZ",points,radii,length,origin=(start,0,0))
    if kind.startswith("api"):
        shape=shape.intersect(cq.Solid.makeBox(length+2,40,10,cq.Vector(start-1,-20,0))).clean()
    return shape


def tray(kind="original-groove",gap=140,spacing=130,clearance=0.3,board_thickness=7):
    """Complete tray with blind stops, rim and three pad pockets."""
    end=gap+20-5
    cx,w,h=(end+1)/2,end-1,board_thickness+3
    body=rounded_rectangle("XY",cx,0,w,220,5,h)
    recess=rounded_rectangle("XY",cx,0,w-5,215,2.5,-3,origin=(0,0,h))
    body=body.cut(recess)
    for y in (-spacing/2,spacing/2):
        tool=rail_tool(kind,gap-6+0.5-5,0,clearance=clearance).translate((0,y,0))
        body=body.cut(tool)
    for y in (-80,0,80):
        body=body.cut(cq.Solid.makeCylinder(4.2,1.5,cq.Vector(gap+5,y,-0.5)))
    return body.clean()


def support(kind="original-rail",gap=140,clearance=0.3):
    """Tapered A plate, full-length windows, guide bores and rail."""
    body=prism("XZ",[(gap-55,-120),(gap,-120),(gap,0),(8,0)],
               {0:2,1:3,3:2},12,centered=True)
    edges=[e for e in body.Edges() if (e.Center()-cq.Vector(gap,0,0)).Length<1e-6]
    assert len(edges)==1
    body=body.chamfer(2,None,edges)
    for x,z in [(gap-54,-106),(gap-46.5,-76)]:
        body=body.cut(cq.Solid.makeCylinder(2.25,14,cq.Vector(x,-7,z),cq.Vector(0,1,0)))
    for x,z in [(gap-22,-92),(gap-22,-60),(gap-22,-28),
                (gap-54,-60),(gap-54,-28),(gap-86,-28)]:
        body=body.cut(rounded_rectangle("XZ",x,z,24,20,4,14,centered=True))
    body=body.fuse(rail_tool(kind,gap-18,12,clearance=clearance)).clean()
    for z in (-96,-60,-24):
        body=body.cut(cq.Solid.makeCylinder(4.2,1.5,cq.Vector(gap-1,0,z),cq.Vector(1,0,0)))
    return body.clean()


def vertical_tool(kind,length,bottom,center_y,clearance=0.3):
    """Independent longitudinal B1/B2 key and groove profiles."""
    root,wide,depth=1.2,2.1,3
    if kind=="original-key":
        pts=[(-root,-0.5),(root,-0.5),(root,0),(wide,depth),(-wide,depth),(-root,0)]
        radii={3:0.35,4:0.35}
    elif kind=="original-slot":
        root+=clearance
        wide+=clearance
        depth+=clearance
        pts=[(-root,-0.5),(root,-0.5),(root,0),(wide,depth),(-wide,depth),(-root,0)]
        radii={3:0.25,4:0.25}
    else:
        angle=atan(3/0.9)
        c=clearance if kind=="api-slot" else 0
        root+=c/sin(angle)
        wide+=c/sin(angle)+c/tan(angle)
        depth+=c
        pts=[(-root-2,-0.5),(root+2,-0.5),(root+2,0),(root,0),(wide,depth),
             (-wide,depth),(-root,0),(-root-2,0)]
        radii={3:0.35,4:0.35+c,5:0.35+c,6:0.35}
    shape=prism("XY",[(8.5+x,center_y+y) for x,y in pts],radii,length,origin=(0,0,bottom))
    if kind.startswith("api"):
        shape=shape.intersect(cq.Solid.makeBox(20,10,length+2,cq.Vector(0,center_y,bottom-1))).clean()
    return shape


def cheek(kind,gap=140,clearance=0.3):
    """Complete housing or cover, including slots and rounded windows."""
    body=prism("XZ",[(5,-118),(gap-39,-118),(gap-24,-16),(5,-16)],{1:2},6,centered=True)
    slot=(cq.Workplane("XZ").center(gap-47.25,-71)
          .slot2D(hypot(17.5,70)+8.5,8.5,degrees(atan2(70,17.5))).extrude(4,both=True).val())
    body=body.cut(slot)
    for x in (24,56):
        for z in (-100,-68,-36):
            body=body.cut(rounded_rectangle("XZ",x,z,16,18,4,8,centered=True))
    if kind.endswith("key"):
        body=body.fuse(cq.Solid.makeBox(5,13.1,102,cq.Vector(5,2.5,-118)))
        for z in (-108,-76,-44):
            body=body.fuse(vertical_tool(kind,22,z,15.6,clearance))
    else:
        body=body.cut(vertical_tool(kind,92.8,-108.3,-3,clearance))
    for points in ([(5,-16),(6,-16),(5,-17)],[(5,-118),(6,-118),(5,-117)]):
        body=body.cut(prism("XZ",points,{},52,centered=True))
    if kind.endswith("key"):
        for z in (-100,-68,-36):
            body=body.cut(cq.Solid.makeCylinder(4.2,1.5,cq.Vector(4.5,6.3,z),cq.Vector(1,0,0)))
    return body.clean()


def placed(mode,travel):
    """Seven printed parts at one original travel position."""
    parts={"tray":tray(mode+"-groove"),"support":support(mode+"-rail"),
           "housing":cheek(mode+"-key"),"cover":cheek(mode+"-slot")}
    result={"Tray":parts["tray"].translate((5,0,0))}
    for side,y in (("L",-65),("R",65)):
        result["Support "+side]=parts["support"].translate((0,y,0))
        result["Housing "+side]=parts["housing"].translate((2-travel/4,y-9.3,-travel))
        result["Cover "+side]=parts["cover"].translate((2-travel/4,y+9.3,-travel))
    return result
