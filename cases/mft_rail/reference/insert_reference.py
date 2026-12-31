"""Independent CadQuery reconstruction of the original MFT corner insert.

The historical STEP and original nominal volume are the cross-check.
The root fillets are selected by actual edge coordinates and length.
"""
from math import hypot, sqrt
import cadquery as cq


def insert(radius=0.8, length=10, notch=1.2):
    """Build the quarter-circle core, two clip pairs and two concave root rounds."""
    e=3.2/sqrt(2)
    end=(3.2+length)/sqrt(2)
    r=notch/sqrt(2)
    outer=18
    core=(cq.Workplane("XY").moveTo(-outer,0).lineTo(-2*e,0)
          .lineTo(-e-r,-e+r).lineTo(-end-r,-end+r)
          .threePointArc((-end-r,-end-r),(-end+r,-end-r))
          .lineTo(-e+r,-e-r).lineTo(0,-2*e).lineTo(0,-outer)
          .threePointArc((-outer/sqrt(2),-outer/sqrt(2)),(-outer,0))
          .close().extrude(26.6).val())
    clips=(
        ([(-1,-16.5),(4.5,-16.5),(5.5,-15.5),(5.5,-13.3),(-1,-13.3)],17.5),
        ([(0.5,-16),(0.5,-18.25),(3.3,-18.25),(4.5,-16.5),(4.5,-16)],12),
    )
    for points,height in clips:
        for reflected in (False,True):
            pts=[(y,x) for x,y in points] if reflected else points
            part=(cq.Workplane("XY",origin=(0,0,(26.6-height)/2))
                  .polyline(pts).close().extrude(height).val())
            core=core.fuse(part).clean()
    if radius:
        edges=[e for e in core.Edges()
               if e.geomType()=="LINE" and abs(e.Length()-17.5)<1e-6
               and min(hypot(e.Center().x-a,e.Center().y-b)
                       for a,b in ((0,-13.3),(-13.3,0)))<1e-6]
        assert len(edges)==2
        core=core.fillet(radius,edges)
    assert core.isValid() and len(core.Solids())==1
    return core
