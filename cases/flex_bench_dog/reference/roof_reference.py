"""Independent CadQuery reconstruction of the original dog and experimental roofs.

Run separately with CadQuery 2.8.0 and OCP 7.9.3.1. No CBF import. The
original flat geometry is cross-checked against the retained catalog
STEP; the rounded candidates are separate geometry targets.
"""

from math import cos, radians, sin, sqrt

import cadquery as cq


def round_cross(span, width, radius, bottom, height):
    """Extrude a cross whose four reentrant plan corners are rounded."""
    h, s = width/2, span/2
    points = [(-s,-h),(-h,-h),(-h,-s),(h,-s),(h,-h),(s,-h),
              (s,h),(h,h),(h,s),(-h,s),(-h,h),(-s,h)]
    wire = cq.Workplane("XY",origin=(0,0,bottom)).polyline(points).close().val()
    vertices = [v for v in wire.Vertices()
                if abs(abs(v.X)-h)<1e-8 and abs(abs(v.Y)-h)<1e-8]
    wire = wire.fillet2D(radius,vertices)
    return cq.Solid.extrudeLinear(wire,[],cq.Vector(0,0,height))


def circle_at(shape, point):
    """Find a circular rim by its distance to a known point."""
    vertex = cq.Vertex.makeVertex(*point)
    edge = min((e for e in shape.Edges() if e.geomType()=="CIRCLE"),
               key=lambda e:e.distance(vertex))
    assert edge.distance(vertex)<1e-6
    return edge


def measure(hole=20,interference=0.2,rim=22,above=20,insertion=20,
            width=1.5,corner=0.5,installed=0,*,roof=0,mode="fillet"):
    """Build the geometric target without CBF's face-selection implementation."""
    collar = cq.Solid.makeCylinder(rim/2,1.5)
    collar = collar.chamfer(1,1,[circle_at(collar,(rim/2,0,0))])
    head = cq.Solid.makeCylinder(hole/2,above-1.5,cq.Vector(0,0,1.5))
    head = head.chamfer(0.6,0.6,[circle_at(head,(hole/2,0,above))])
    r = (hole+interference*(1-installed))/2
    origin = cq.Vector(0,0,-insertion)
    stem = (cq.Solid.makeCone(r,hole/2,insertion,origin) if r!=hole/2
            else cq.Solid.makeCylinder(r,insertion,origin))
    dog = collar.fuse(head).fuse(stem).clean()
    dog = dog.chamfer(1,1,[circle_at(dog,(r,0,-insertion))])
    span = hole+interference+2
    if mode=="fillet":
        cutter = round_cross(span,width,corner,-insertion,insertion-4)
        if roof:
            edges = [e for e in cutter.Edges()
                     if abs(e.BoundingBox().zmin+4)<1e-6
                     and abs(e.BoundingBox().zmax+4)<1e-6]
            cutter = cutter.fillet(roof,edges)
    elif mode=="arch":
        half = width/2
        spring = -4-half
        lower = round_cross(span,width,corner,-insertion,insertion+spring)
        arch = (cq.Workplane("XZ").moveTo(-half,-insertion)
                .lineTo(half,-insertion).lineTo(half,spring)
                .threePointArc((0,-4),(-half,spring)).close()
                .extrude(span/2,both=True).val())
        cutter = lower.fuse(arch).fuse(arch.rotate((0,0,0),(0,0,1),90)).clean()
    else:
        raise ValueError(f"Unknown roof mode: {mode}")
    dog = dog.cut(cutter).clean()

    # Independent artwork: a ring and clipped rectangular radial strokes,
    # rather than the CBF outline with its three inset rhombus islands.
    def hex_prism(apothem):
        radius = apothem/cos(radians(30))
        points = [(radius*cos(radians(a)),radius*sin(radians(a)))
                  for a in range(30,390,60)]
        return cq.Workplane("XY",origin=(0,0,above)).polyline(points).close().extrude(-0.6).val()

    outer = hex_prism(4*sqrt(3)/2+0.3)
    engraving = outer.cut(hex_prism(4*sqrt(3)/2-0.3))
    for angle in (-90,30,150):
        bar = (cq.Workplane("XY",origin=(0,0,above)).center(2,0)
               .rect(4,0.6).extrude(-0.6).val().rotate((0,0,0),(0,0,1),angle))
        engraving = engraving.fuse(bar.intersect(outer)).clean()
    dog = dog.cut(engraving).clean()
    assert dog.isValid() and len(dog.Solids())==1
    return dog


if __name__=="__main__":
    for mode,roof in (("fillet",0),("fillet",0.5),("fillet",0.6),("arch",0)):
        solid = measure(mode=mode,roof=roof)
        print(mode,roof,solid.Volume(tol=1e-10))
