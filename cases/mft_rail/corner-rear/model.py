"""Original MFT open-frame corner bracket, rear handing."""
from cbf import Axis, Edges, Linear, Outline, Parameter, Plane, Sketch

wall_thickness_mm = Parameter(5)
foot_thickness_mm = Parameter(6)
rail_bolt_diameter_mm = Parameter(8.5)
fixing_y_mm = Parameter(118)
pad_width_mm = Parameter(30)
rib_width_mm = Parameter(6)
mft_screw_diameter_mm = Parameter(8.5)
screwdriver_clearance_diameter_mm = Parameter(18)
screw_seat_thickness_mm = Parameter(5)

wall = wall_thickness_mm
foot_height = foot_thickness_mm
height = 27 + foot_height
pad = pad_width_mm
rib = rib_width_mm
near = fixing_y_mm - pad/2
far = fixing_y_mm + pad/2


def rounded_prism(points, rounded, h):
    """Draw the independent reference's exact rounded vertices."""
    with Sketch(Plane.XY) as profile:
        path = Outline(*points[0])
        for i, point in enumerate(points[1:], 1):
            path.line_to(*point, radius=2 if i in rounded else None)
        path.close(radius=2 if 0 in rounded else None)
    return profile.extrude(h)


def window(points):
    """A full-height opening, with all original R2 vertices rounded."""
    return rounded_prism(points, range(len(points)), height)


def rail_bore():
    """Revolve the complete two-bevel rail screw clearance section."""
    radius = rail_bolt_diameter_mm/2
    with Sketch(Plane.XZ) as section:
        (Outline(0,-1).line_to(radius+0.4,-1)
         .line_to(radius+0.4,0).line_to(radius,0.4)
         .line_to(radius,wall-0.4).line_to(radius+0.4,wall)
         .line_to(radius+0.4,wall+1).line_to(0,wall+1).close())
    return section.revolve(Axis.Y)


def worktop_tool():
    """M8 access from below, with the original flat washer seat."""
    a = screwdriver_clearance_diameter_mm/2
    b = mft_screw_diameter_mm/2
    seat = height-screw_seat_thickness_mm
    with Sketch(Plane.XZ) as section:
        (Outline(0,0).line_to(a+0.4,0).line_to(a,0.4)
         .line_to(a,seat).line_to(b,seat)
         .line_to(b,height-0.4).line_to(b+0.4,height)
         .line_to(0,height).close())
    return section.revolve(Axis.Y).move(x=fixing_x_mm,y=fixing_y_mm)

arm_length_mm = Parameter(75)
long_arm_mm = Parameter(145)
fixing_x_mm = Parameter(34)
rail_hole_first_mm = Parameter(12.5)
rail_hole_second_mm = Parameter(62.5)

arm = arm_length_mm
long = long_arm_mm
left = fixing_x_mm-pad/2
right = fixing_x_mm+pad/2
blank = rounded_prism([(0,0),(arm,0),(arm,wall),(right,wall),(right,far),
                       (left,far),(wall,far+2),(wall,long),(0,long)],
                      (2,3,4,5,6,7),height)
lower = window([(wall,wall),(right-rib,wall),(right-rib,near),(left,near),(wall,near-8)])
upper = window([(wall,near-8+rib),(left,near+rib),(left,far-rib),(wall,far+2-rib)])
frame = blank-lower-upper
frame = frame.chamfer(0.8,Edges.around(blank.top))

with Sketch(Plane.XY) as profile:
    (Outline(0,0).line_to(arm,0,name="seat_x")
     .line_to(arm,-18,radius=2,name="end_x")
     .line_to(0,-18,name="outer_x")
     .arc_to(-18,0,through=(-18*2**-0.5,-18*2**-0.5),name="round")
     .line_to(-18,long,radius=2,name="outer_y")
     .line_to(0,long,name="end_y").close(name="seat_y"))
foot = profile.extrude(foot_height)
foot_finished = foot.chamfer(0.8,*(Edges.between(foot.top,foot.face(name))
                             for name in ("end_x","outer_x","round","outer_y","end_y")),
                             tangent_chain=True)
body = (frame+foot_finished).chamfer(0.8,Edges.around(blank.bottom),Edges.around(foot.bottom))
z = foot_height+13.5
spacing = rail_hole_second_mm-rail_hole_first_mm
short = rail_bore().rotate(x=-90).move(x=rail_hole_first_mm,z=z)
body = (body-short).pattern(short,Linear(2,x=spacing))
long_bore = rail_bore().rotate(y=90).move(y=rail_hole_first_mm,z=z)
body = (body-long_bore).pattern(long_bore,Linear(2,y=spacing))
body = body-worktop_tool()
model = body.rotate(z=-45).mirror(Plane.XZ).rotate(z=45)
