"""Full 31-solid shelf with all original linked guide hardware occurrences."""
from cbf import (Axis, Box, Component, Cylinder, Dovetail, Edges, Linear, Outline,
                 Parameter, Plane, Rectangle, Rectangular, Sketch, Slot, cadmath)
gap_mm = Parameter(140)
bracket_width_mm = Parameter(18)
overlap_mm = Parameter(20)
shelf_length_mm = Parameter(220)
board_thickness_mm = Parameter(7)
rim_height_mm = Parameter(3)
rim_width_mm = Parameter(2.5)
bracket_spacing_mm = Parameter(130)
dovetail_clearance_mm = Parameter(0.3)
drop_mm = Parameter(120)
travel_mm = Parameter(20)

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

def build_tray():
    """Complete original tray, including both blind grooves and all pad seats."""
    end = gap_mm + overlap_mm - 5
    width = end - 1
    center = (end+1)/2
    height = board_thickness_mm + rim_height_mm
    with Sketch(Plane.XY) as outline:
        Rectangle(width, shelf_length_mm, radius=5).at(x=center)
    board = outline.extrude(height)
    with Sketch(Plane.XY.offset(height)) as recess:
        Rectangle(width-2*rim_width_mm, shelf_length_mm-2*rim_width_mm,
                  radius=5-rim_width_mm).at(x=center)
    board = board - recess.extrude(-rim_height_mm)
    length = gap_mm - 6 + 0.5 - 5
    root = 3.5+dovetail_clearance_mm
    tip = bracket_width_mm/3+dovetail_clearance_mm
    with Sketch(Plane.YZ) as profile:
        polygon([(-root,-0.5),(root,-0.5),(root,0),(tip,2.5),
                 (tip,3.1+dovetail_clearance_mm),(-tip,3.1+dovetail_clearance_mm),
                 (-tip,2.5),(-root,0)])
    groove = profile.extrude(length).move(y=-bracket_spacing_mm/2)
    board = (board-groove).pattern(groove, Linear(2, y=bracket_spacing_mm))
    pocket = Cylinder(d=8.4,h=1.5).at(x=gap_mm+overlap_mm/2-5,
                                     y=-shelf_length_mm/2+30,z=0.25)
    return (board-pocket).pattern(pocket, Linear(3,y=(shelf_length_mm-60)/2))
def build_support():
    """Original tapered A plate, six windows, two bores, rail and three pads."""
    thickness = bracket_width_mm*2/3
    with Sketch(Plane.XZ) as outline:
        (Outline(gap_mm-55,-drop_mm).line_to(gap_mm,-drop_mm,radius=3,name="bottom")
         .line_to(gap_mm,0,name="cabinet").line_to(8,0,radius=2,name="seat")
         .close(radius=2,name="diagonal"))
    stock = outline.extrude(thickness,centered=True)
    plate = stock.chamfer(2,Edges.between(stock.face("cabinet"),stock.face("seat")))
    bore = Cylinder(d=4.5,h=thickness+2,axis=Axis.Y).at(x=gap_mm-54,z=-106)
    plate = (plate-bore).pattern(bore,Linear(2,x=7.5,z=30))
    outer = opening(gap_mm-22,-drop_mm+28,24,20,thickness)
    plate = (plate-outer).pattern(outer,Linear(3,z=32))
    inner = opening(gap_mm-54,-60,24,20,thickness)
    plate = (plate-inner).pattern(inner,Linear(2,z=32))
    plate = plate-opening(gap_mm-86,-28,24,20,thickness)
    length = gap_mm-6-12
    root = 3.5
    tip = thickness/2
    with Sketch(Plane.YZ.offset(12)) as profile:
        polygon([(-root,-0.5),(root,-0.5),(root,0),(tip,2.5),
                 (tip,3.1),(-tip,3.1),(-tip,2.5),(-root,0)],{4:0.2,5:0.2})
    rail = profile.extrude(length)
    plate = plate+rail
    pocket = Cylinder(d=8.4,h=1.5,axis=Axis.X).at(x=gap_mm-0.25,z=-96)
    return (plate-pocket).pattern(pocket,Linear(3,z=36))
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
def build_cover():
    """Original B2 cheek with one top-entry groove and a closed lower stop."""
    plate = cheek()
    thickness = bracket_width_mm/3
    inner = -thickness/2
    bottom = -108.3
    length = 92.8
    root = 1.2+dovetail_clearance_mm
    tip = 2.1+dovetail_clearance_mm
    depth = 3+dovetail_clearance_mm
    with Sketch(Plane.XY.offset(bottom)) as profile:
        polygon([(8.5-root,inner-0.5),(8.5+root,inner-0.5),(8.5+root,inner),
                 (8.5+tip,inner+depth),(8.5-tip,inner+depth),(8.5-root,inner)],{3:0.25,4:0.25})
    groove = profile.extrude(length)
    return bevel_wall(plate-groove)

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


with Component("Bathroom Gap Shelf") as model:
    with Component("Support") as support:
        build_support()
    support.copy().move(y=bracket_spacing_mm/2)
    support.move(y=-bracket_spacing_mm/2)
    shift_x = 2-travel_mm/4
    side = bracket_width_mm/2+0.3
    with Component("Housing") as housing:
        build_housing()
    housing.copy().move(x=shift_x,y=bracket_spacing_mm/2-side,z=-travel_mm)
    housing.move(x=shift_x,y=-bracket_spacing_mm/2-side,z=-travel_mm)
    with Component("Cover") as cover:
        build_cover()
    cover.copy().move(x=shift_x,y=bracket_spacing_mm/2+side,z=-travel_mm)
    cover.move(x=shift_x,y=-bracket_spacing_mm/2+side,z=-travel_mm)
    with Component("Tray") as tray:
        build_tray()
    tray.move(x=5)

    # Build one definition per hardware type; copy all occurrences before
    # applying any placements. These parts do not move with the housing.
    with Component("Guide Bolt") as bolt:
        build_bolt()
    sleeve_length = bracket_width_mm/3+0.6
    with Component("Guide Sleeve") as sleeve:
        ring(8,sleeve_length)
    with Component("Guide Washer") as washer:
        ring(12,1)
    with Component("Guide Nut") as nut:
        build_nut()
    guides = [(bolt,sleeve,sleeve.copy(),washer,washer.copy(),nut)]
    for _ in range(3):
        guides.append((bolt.copy(),sleeve.copy(),sleeve.copy(),
                       washer.copy(),washer.copy(),nut.copy()))
    stations = [(x,y,z) for y in (-bracket_spacing_mm/2,bracket_spacing_mm/2)
                for x,z in ((gap_mm-54,-106),(gap_mm-46.5,-76))]
    center = bracket_width_mm/3
    under_head = center+sleeve_length+1
    offsets = (-under_head,-center-sleeve_length/2,center+sleeve_length/2,
               -under_head+0.5,under_head-0.5,under_head+2.5)
    for (x,y,z),group in zip(stations,guides):
        for part,offset in zip(group,offsets):
            part.move(x=x,y=y+offset,z=z)
