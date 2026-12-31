"""Independent full guide square reconstruction with CadQuery 2.8.

Build planar prisms, individual rib cuts, a loft and explicit intersections.
No CBF import. API candidates use independent offset lines and wire rounds.
"""
from math import atan,cos,degrees,floor,pi,radians,sin,sqrt,tan

import cadquery as cq


def prism(plane,points,radii,length,origin=(0,0,0),centered=False):
    """Round specified vertices in a planar wire, then extrude."""
    wp=cq.Workplane(plane,origin=origin)
    wire=wp.polyline(points).close().val()
    for radius in sorted(set(radii.values())):
        targets=[points[i] for i,v in radii.items() if v==radius]
        vertices=[v for v in wire.Vertices()
                  if any((v.Center()-wp.plane.toWorldCoords(p)).Length<1e-6 for p in targets)]
        assert len(vertices)==len(targets)
        wire=wire.fillet2D(radius,vertices)
    direction=wp.plane.zDir
    if centered:
        wire=wire.translate(direction*(-length/2))
    return cq.Solid.extrudeLinear(wire,[],direction*length)


def outline(x0,x1,y0,y1,z):
    """Eight-sided plan preserving the original four 1 mm corner bevels."""
    return (cq.Workplane("XY",origin=(0,0,z))
            .polyline([(x0+1,y0),(x1-1,y0),(x1,y0+1),(x1,y1-1),
                       (x1-1,y1),(x0+1,y1),(x0,y1-1),(x0,y0+1)]).close().val())


def plate(x0,x1,width,z):
    return cq.Solid.extrudeLinear(outline(x0,x1,-width,0,z),[],cq.Vector(0,0,12))


def ribs(body,z,width,spans,cross):
    """Subtract each recess separately, then union the two diagonal ribs."""
    count=floor((width-20)/10)+1
    first=-width/2-(count-1)*5
    web=z+5
    points=[(-2.5,0),(2.5,0),(3,-4.5),(3.5,-5),(3.5,-6),
            (-3.5,-6),(-3.5,-5),(-3,-4.5)]
    for left,right in spans:
        for i in range(count):
            body=body.cut(prism("YZ",points,{0:1,1:1},right-left,
                                origin=((left+right)/2,first+i*10,web),centered=True))
    left,right=cross
    rx,ry=right-left,width-8
    length=sqrt(rx*rx+ry*ry)
    angle=degrees(atan(ry/rx))
    points=[(-4,0.5),(4,0.5),(4,0),(2.5,0),(2,-4.5),(1.5,-5),
            (-1.5,-5),(-2,-4.5),(-2.5,0),(-4,0)]
    for a in (-angle,angle):
        rib=prism("YZ",points,{3:1,8:1},length,centered=True)
        rib=rib.rotate((0,0,0),(0,0,1),a).translate(((left+right)/2,-width/2,web))
        body=body.fuse(rib).clean()
    return body


def original_section(groove,width,clearance=0.35):
    """Separate R0.5 entrance arcs, R0.6 shoulders and R0.8 feet."""
    depth=5+(0.4 if groove else 0)
    neck=6+(clearance if groove else 0)
    foot=neck+(depth-1)*0.6
    wp=cq.Workplane("XZ").moveTo(-foot,-depth).lineTo(foot,-depth).lineTo(neck,-1)
    if groove:
        outer=neck+0.5
        diag=0.5/sqrt(2)
        wp=(wp.lineTo(neck,-0.5).threePointArc((outer-diag,-0.5+diag),(outer,0))
            .lineTo(outer,1).lineTo(-outer,1).lineTo(-outer,0)
            .threePointArc((-outer+diag,-0.5+diag),(-neck,-0.5)).lineTo(-neck,-1))
    else:
        wp=wp.lineTo(neck,1).lineTo(-neck,1).lineTo(-neck,-1)
    wire=wp.close().val()
    for radius,targets in [(0.8,[(-foot,-depth),(foot,-depth)]),
                           (0.6,[(-neck,-1),(neck,-1)])]:
        vertices=[v for v in wire.Vertices()
                  if any((v.Center()-wp.plane.toWorldCoords(p)).Length<1e-6 for p in targets)]
        assert len(vertices)==2
        wire=wire.fillet2D(radius,vertices)
    return (cq.Solid.extrudeLinear(wire,[],cq.Vector(0,-(width+10),0))
            .translate((0,(width+10)/2,0)))


def api_section(groove,width,clearance=0.35):
    """Normal-offset section, with a temporary flange for concave foot rounds."""
    c=clearance if groove else 0
    angle=atan(1/0.6)
    root=6+c
    shoulder=1.25-c*tan(pi/4-angle/2)
    tip=8.4+c/sin(angle)+c/tan(angle)
    depth=5.25+c
    r=0.6
    z0=0 if groove else 0.25
    points=[(-root-2,-0.5),(root+2,-0.5),(root+2,0),(root,0),(root,shoulder),
            (tip,depth),(-tip,depth),(-root,shoulder),(-root,0),(-root-2,0)]
    nr=r+(clearance if not groove else 0)
    radii={3:r,4:nr,5:r+c,6:r+c,7:nr,8:r}
    tool=prism("XZ",[(x,z0-z) for x,z in points],radii,width+10,centered=True)
    # Trim the flange: the authored rail or groove begins at its interface.
    return tool.intersect(cq.Solid.makeBox(60,width+12,20,
                          cq.Vector(-30,-(width+12)/2,z0-20))).clean()


def station_tool(mode,groove,width,x,clearance=0.35):
    section=original_section if mode=="original" else api_section
    return (section(groove,width,clearance).rotate((0,0,0),(0,0,1),-3)
            .translate((x,-width/2,0)))


def dimensions(jaw_width,spacing,offset,slot):
    ready=0.25-3*sin(radians(3))
    left=ready-jaw_width
    loc_left=offset+0.25
    loc_neck=loc_left+2.156
    loc_right=loc_left+1.906+slot-0.428
    right=loc_right+39.781
    center=0.25-jaw_width/2-3.25
    return ready,left,right,loc_left,loc_neck,loc_right,(center-spacing/2,center+spacing/2)


def base(mode,width=80,jaw_width=86,spacing=38,offset=50.063,slot=8.428,clearance=0.35):
    """Full fixed square with original locator and reinforcement."""
    _,left,right,ll,ln,lr,(a,b)=dimensions(jaw_width,spacing,offset,slot)
    body=plate(left,right,width,-12)
    spans=[(left+4,a-13),(a+13,b-13),(b+13,ll-4.313),(lr+4.781,right-4)]
    body=ribs(body,-12,width,spans,spans[2])
    for x in (a,b):
        body=body.cut(station_tool(mode,True,width,x,clearance))
    foot=cq.Solid.extrudeLinear(outline(ln,lr,-width,0,-1),[],cq.Vector(0,0,3.1))
    ramp=cq.Solid.makeLoft([outline(ln,lr,-width,0,2.1),outline(ll,lr,-width,0,4.256)],True)
    top=cq.Solid.extrudeLinear(outline(ll,lr,-width,0,4.256),[],cq.Vector(0,0,3.544))
    return body.fuse(foot).fuse(ramp).fuse(top).clean()


def jaw(mode,width=80,jaw_width=86,spacing=38):
    """Full jaw with square-ended keys and original selective edge chamfers."""
    ready,left,_,_,_,_,(a,b)=dimensions(jaw_width,spacing,50.063,8.428)
    body=plate(left,ready,width,0.25)
    spans=[(left+4,a-10),(a+10,b-10),(b+10,ready-8)]
    body=ribs(body,0.25,width,spans,spans[1])
    for x in (a,b):
        rear,front=-width+3,-3
        envelope=prism("YZ",[(rear,-3.5),(rear+1.5,-5),(front-1.5,-5),
                             (front,-3.5),(front,2),(rear,2)],{},
                       jaw_width,origin=(x,0,0),centered=True)
        key=station_tool(mode,False,width,x).intersect(envelope).clean()
        if mode=="original":
            edges=[e for e in key.Edges() if e.geomType()=="LINE"
                   and e.BoundingBox().zlen>1e-7 and e.BoundingBox().xlen<1e-7
                   and e.BoundingBox().ylen<1e-7]
            assert len(edges)==4
            key=key.chamfer(0.25,None,edges)
        body=body.fuse(key).clean()
    return body
