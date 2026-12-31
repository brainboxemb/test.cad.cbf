"""Independent analytic targets for selected upstream SolidCraft regressions.

---
rules: [JOIN, CUT-01, PATTERN-07, CHAMFER-01, FILLET-01, EDGE-04, PARAMETER-01]
"""
from math import acos, atan2, cos, hypot, pi, sin, sqrt, tan

from cases.spec import Case, Edit

SOURCE = "https://github.com/tangency-labs/solidcraft/tree/90264cb2467e117663a5d322ad27c3f5b7319b68"


def coaxial(offset=20):
    """Union of equal concentric cylinders; the overlap is counted once."""
    return pi*100*(30+offset),((-10,-10,0),(10,10,30+offset)),(
        ((0,0,0.1),True),((0,0,offset+0.1),True),((9.9,0,29.9),True),
        ((0,0,30.1),True),((9.9,0,30+offset-0.1),True),
        ((10.1,0,25),False),((0,0,30+offset+0.1),False))


def centers(ring_radius=25):
    """The actual 25 grid and eight circular hole locations."""
    return ([(15*i-30,15*j-30) for i in range(5) for j in range(5)]
            +[(ring_radius*cos(i*pi/4),ring_radius*sin(i*pi/4)) for i in range(8)])


def disk_union_area(points,radius):
    """Integrate only exposed circle arcs using Green's theorem.

    Merge angular intervals hidden inside other disks, then integrate
    (x dy - y dx)/2 along uncovered arcs. Triple overlaps count only once.
    """
    points = list(dict.fromkeys(points))
    area = 0.0
    turn = 2*pi
    for x,y in points:
        hidden = []
        for u,v in points:
            distance = hypot(u-x,v-y)
            if distance == 0 or distance >= 2*radius:
                continue
            half = acos(distance/(2*radius))
            start = (atan2(v-y,u-x)-half)%turn
            end = start+2*half
            hidden.append((start,min(end,turn)))
            if end>turn:
                hidden.append((0,end-turn))
        cursor = 0.0
        for start,end in sorted(hidden)+[(turn,turn)]:
            if start>cursor:
                area += (radius**2*(start-cursor)
                         +radius*x*(sin(start)-sin(cursor))
                         -radius*y*(cos(start)-cos(cursor)))/2
            cursor=max(cursor,end)
    return area


def overlapping(ring_radius=25):
    """Plate volume minus the exact union of all 33 hole sections."""
    holes = centers(ring_radius)
    volume = 50000-5*disk_union_area(holes,5)
    points = set(holes)
    for x,y in holes:
        for i in range(16):
            angle=(i+0.5)*pi/8
            for radius in (4.8,5.2):
                points.add((x+radius*cos(angle),y+radius*sin(angle)))
    points.update((x,y) for x in range(-48,49,6) for y in range(-48,49,6))
    # Avoid a classification ray through tangent circle vertices.
    points = {(x+0.013,y+0.019) for x,y in points}
    probes = []
    for x,y in sorted(points):
        distance=min(hypot(x-u,y-v) for u,v in holes)
        if abs(distance-5)>0.02:
            probes.append(((x,y,2.5),distance>5))
    return volume,((-50,-50,0),(50,50,5)),tuple(probes)


def rounded_octagon(radius=2):
    """Integrate the inward offset of the octagonal top through the fillet."""
    area=40*30-4*5**2/2
    perimeter=2*(30+20)+4*5*sqrt(2)
    removed=(perimeter*radius**2*(1-pi/4)
             -8*tan(pi/8)*radius**3*(5/3-pi/2))
    probes=[((20,15,19.9),True),((2,2,10),False),((3,3,10),True)]
    z=20-radius/4
    inset=radius*(1-sqrt(1-0.75**2))
    for distance in (inset-0.1,inset+0.1):
        wanted=distance>inset
        probes.extend([((20,distance,z),wanted),
                       ((2.5+distance/sqrt(2),2.5+distance/sqrt(2),z),wanted)])
    return area*20-removed,((0,0,0),(40,30,20)),tuple(probes)


def lid(rib_height=11.7):
    """Rounded plate, skirt with notch, and four exact overlapping rib joins."""
    plate=(76.8*89.3-(4-pi)*9-68*61-44*10)*2.4
    skirt=(71.5*84-68.5*81-22*1.5)*3
    rib=1.6*6*rib_height-1.35*6*3
    probes=[((100.1,0.1,1),False),((102,2,1),True),
            ((138.4,40,1),False),((138.4,75,1),False),
            ((138.4,70,1),True),((138.4,85.8,3),False),
            ((118,85.8,3),True),((103.4,25.5,3),True),
            ((103.4,25.5,1),True),((103.4,25.5,5.3),True)]
    for x in (102.8,172.4):
        for y in (14,48):
            probes.extend([((x+0.8,y+3,rib_height+2.3),True),
                           ((x+0.8,y+3,rib_height+2.5),False),
                           ((x-0.02,y+3,8),False),((x+0.02,y+3,8),True),
                           ((x+1.58,y+3,8),True),((x+1.62,y+3,8),False),
                           ((x+0.8,y-0.02,8),False),((x+0.8,y+0.02,8),True),
                           ((x+0.8,y+5.98,8),True),((x+0.8,y+6.02,8),False)])
    return plate+skirt+4*rib,((100,0,0),(176.8,89.3,2.4+rib_height)),tuple(probes)


def cases():
    """Keep the upstream operation sequence and separate diagnostic controls."""
    groups=(
        (("coaxial-extrudes","coaxial-cylinders"),coaxial,"offset_mm",15,20,"tests/oracle/38-coincident-cylinders"),
        (("overlapping-features","overlapping-explicit"),overlapping,"ring_radius_mm",26,25,"tests/oracle/42-overlapping-patterns"),
        (("chamfer-then-fillet","octagonal-then-fillet"),rounded_octagon,"round_radius_mm",1,2,"tests/oracle/34-chamfer-then-fillet"),
        (("lid-ribs-explicit","lid-ribs-patterned"),lid,"rib_height_mm",13,11.7,"examples/regressions/lid_ribs_flush_with_window.json"),
    )
    for names,oracle,param,changed,nominal,source in groups:
        for name in names:
            edits=tuple(Edit(param,f"{value} mm",*oracle(value),tolerance=0.05)
                        for value in (changed,nominal))
            steps=(1,1) if name in ("overlapping-features","lid-ribs-patterned") else ()
            yield Case("solidcraft_oracle/"+name,
                       "Upstream SolidCraft regression with independent material targets.",
                       *oracle(),origin=SOURCE+"/"+source,solids=1,tolerance=0.05,
                       edits=edits,feature_steps=steps)
