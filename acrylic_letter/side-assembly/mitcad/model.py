"""Original side-dovetail assembly with linked jaws and native text."""
from cbf import Box, Component, Edges, Outline, Parameter, Plane, Rectangle, Sketch, Text

rail_extension_mm = Parameter(4)
fillet_radius_mm = Parameter(0.2)

def build_frame():
    """Make the complete frame with native final rounds."""
    mouth = 33.2 + rail_extension_mm
    # Original catalog hooked cross-section, with 4 mm raised rail extensions.
    left = [
        (-33.2, -3.2), (-27, -3.2), (-26, -1.7), (-26, -0.2),
        (-30.2, -0.2), (-30.2, 2.7), (-30, 3.2), (-30, 4.7),
        (-30.2, 5.2), (-30.2, 10),
    ]
    right = [(-x, z) for x, z in reversed(left)]
    points = left + right + [
        (33.2, 7), (mouth, 7), (mouth, 15), (33.2, 15),
        (33.2, 13), (-33.2, 13), (-33.2, 15),
        (-mouth, 15), (-mouth, 7), (-33.2, 7),
    ]


    def outline(points):
        """Draw one closed polygon in the current sketch."""
        path = Outline(*points[0])
        for point in points[1:]:
            path.line_to(*point)
        path.close()


    with Sketch(Plane.XZ) as section:
        outline(points)
    blank = section.extrude(56, centered=True)

    # Retain the original X brace and four retaining pads.
    tip = 3 * 2**0.5
    side = [(tip, 0), (10, -7), (24, -7), (24, 7), (10, 7)]
    end = [(0, tip), (10, 13), (24, 13), (24, 29),
           (-24, 29), (-24, 13), (-10, 13)]
    with Sketch(Plane.XY.offset(10)) as openings:
        outline(side)
        outline([(-x, y) for x, y in reversed(side)])
        outline(end)
        outline([(x, -y) for x, y in reversed(end)])
    windows = openings.extrude(4)
    frame = blank - windows

    with Sketch(Plane.XY.offset(-4.2)) as pads:
        Rectangle(90, 12)
        Rectangle(90, 18).at(y=23)
        Rectangle(90, 18).at(y=-23)
    pad_tool = pads.extrude(11.2)
    frame = frame - pad_tool

    # Two longitudinal dovetail sockets, preserving the original flank slope.
    groove = [(mouth - 3, 8.6), (mouth + 1, 11 - 1.4 + 1/3),
              (mouth + 1, 11 + 1.4 - 1/3), (mouth - 3, 13.4)]
    with Sketch(Plane.XZ) as guides:
        outline(groove)
        outline([(-x, z) for x, z in reversed(groove)])
    guide_tool = guides.extrude(58, centered=True)
    frame = frame - guide_tool

    # The original model calls Edges.ALL. Collect the boundary edges of every
    # surviving original and cutter face instead, in a single native operation.
    # The pad cutter's upper cap is inside the frame; all other cutter caps
    # are outside the remaining solid or coincident with an open surface.
    return frame.fillet(
        fillet_radius_mm,
        Edges.around(blank.side),
        Edges.around(blank.top),
        Edges.around(blank.bottom),
        Edges.around(windows.side),
        Edges.around(pad_tool.side),
        Edges.around(pad_tool.top),
        Edges.around(guide_tool.side),
    )

def build_jaw():
    """Make the original rounded retaining jaw."""
    mouth = 33.2 + rail_extension_mm
    face = mouth + 0.2
    root = mouth - 3 + 0.2
    center = 11
    root_half = 2.4 - 0.2 / 3 - 0.2
    neck_half = 1.4 - 0.2 / 3 - 0.2

    with Sketch(Plane.XZ) as section:
        (
            Outline(root, center - root_half)
            .line_to(face, center - neck_half, name="lower_flank")
            .line_to(face + 3, center - neck_half, name="base")
            .line_to(face + 3, 18.2, name="outer")
            .line_to(28, 18.2, name="lip_top")
            .line_to(28, 16.2, name="lip_tip")
            .line_to(face, 16.2, name="lip_bottom")
            .line_to(face, center + neck_half, name="neck")
            .line_to(root, center + root_half, name="upper_flank")
            .close(name="root")
        )

    jaw = section.extrude(54, centered=True)
    # CBF has no all-edge selector at this revision (#78). A nine-sided
    # prism has nine longitudinal edges and eighteen end edges. Select all
    # 27 explicitly in one native fillet; no rounds are omitted.
    names = ("lower_flank", "base", "outer", "lip_top", "lip_tip",
             "lip_bottom", "neck", "upper_flank", "root")
    return jaw.fillet(
        fillet_radius_mm,
        *(Edges.between(jaw.face(a), jaw.face(b))
          for a, b in zip(names, names[1:] + names[:1])),
        *(Edges.between(jaw.face(name), cap)
          for name in names for cap in (jaw.top, jaw.bottom)),
    )

with Component("Acrylic Letter Clamp") as model:
    with Component("Base Frame", color="#50545B"):
        build_frame()
    with Component("Jaw", color="#287CBA") as jaw:
        build_jaw()
    jaw.copy().rotate(z=180)
    with Component("Wooden Slat", color="#C79B65"):
        Box(60, 100, 10).at(z=5)
    with Component("Acrylic Character", color="#D8E9F0"):
        with Sketch(Plane.XY.offset(13)) as profile:
            Text("H", height=60, font="DejaVu Sans", bold=True).rotate(90)
        profile.extrude(3)
