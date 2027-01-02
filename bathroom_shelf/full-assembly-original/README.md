# full-assembly-original

Full 31-solid shelf with fixed guide hardware and adjustable housing.

Source: https://github.com/brainboxemb/catalog.cad.cbpf/tree/f3c54336f149a1f97c2e1a61a2ea5b494e84ceb5/models/subassemblies/bathroom_gap_shelf/

```python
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
```

## solidcraft: PASS

[Measurements and probes](solidcraft/result.json) · [Commands](solidcraft/commands.txt)

![solidcraft](solidcraft/picture.png)

```json
{
  "expected": {
    "volume": 656050.4498647081,
    "bounds": [
      [
        2.0,
        -110,
        -138
      ],
      [
        160,
        110,
        10
      ]
    ],
    "solids": 31,
    "error": null,
    "parts": [
      {
        "name": "Support L",
        "volume": 104208.89154204,
        "bounds": [
          [
            9.65966337,
            -71,
            -120
          ],
          [
            140,
            -59,
            3.1
          ]
        ]
      },
      {
        "name": "Housing L",
        "volume": 56332.3397076,
        "bounds": [
          [
            2.0,
            -77.3,
            -138
          ],
          [
            113.0,
            -55.699999999999996,
            -36
          ]
        ]
      },
      {
        "name": "Cover L",
        "volume": 48255.07645349,
        "bounds": [
          [
            2.0,
            -58.7,
            -138
          ],
          [
            113.0,
            -52.7,
            -36
          ]
        ]
      },
      {
        "name": "Support R",
        "volume": 104208.89154204,
        "bounds": [
          [
            9.65966337,
            59,
            -120
          ],
          [
            140,
            71,
            3.1
          ]
        ]
      },
      {
        "name": "Housing R",
        "volume": 56332.3397076,
        "bounds": [
          [
            2.0,
            52.7,
            -138
          ],
          [
            113.0,
            74.30000000000001,
            -36
          ]
        ]
      },
      {
        "name": "Cover R",
        "volume": 48255.07645349,
        "bounds": [
          [
            2.0,
            71.3,
            -138
          ],
          [
            113.0,
            77.3,
            -36
          ]
        ]
      },
      {
        "name": "Tray",
        "volume": 232926.61021791,
        "bounds": [
          [
            6,
            -110,
            0
          ],
          [
            160,
            110,
            10
          ]
        ]
      },
      {
        "name": "Bolt L1",
        "volume": 574.275439943321,
        "bounds": [
          [
            82.5,
            -82.6,
            -109.5
          ],
          [
            89.5,
            -43.599999999999994,
            -102.5
          ]
        ]
      },
      {
        "name": "Sleeve L1-1",
        "volume": 235.90690474703797,
        "bounds": [
          [
            82,
            -77.6,
            -110
          ],
          [
            90,
            -71.0,
            -102
          ]
        ]
      },
      {
        "name": "Sleeve L1-2",
        "volume": 235.90690474703797,
        "bounds": [
          [
            82,
            -59.0,
            -110
          ],
          [
            90,
            -52.400000000000006,
            -102
          ]
        ]
      },
      {
        "name": "Washer L1-1",
        "volume": 98.57532348801374,
        "bounds": [
          [
            80,
            -78.6,
            -112
          ],
          [
            92,
            -77.6,
            -100
          ]
        ]
      },
      {
        "name": "Washer L1-2",
        "volume": 98.57532348801374,
        "bounds": [
          [
            80,
            -52.4,
            -112
          ],
          [
            92,
            -51.4,
            -100
          ]
        ]
      },
      {
        "name": "Nut L1",
        "volume": 139.56616372109337,
        "bounds": [
          [
            81.95854811567261,
            -51.4,
            -109.5
          ],
          [
            90.04145188432739,
            -46.4,
            -102.5
          ]
        ]
      },
      {
        "name": "Bolt L2",
        "volume": 574.275439943321,
        "bounds": [
          [
            90.0,
            -82.6,
            -79.5
          ],
          [
            97.0,
            -43.599999999999994,
            -72.5
          ]
        ]
      },
      {
        "name": "Sleeve L2-1",
        "volume": 235.90690474703797,
        "bounds": [
          [
            89.5,
            -77.6,
            -80
          ],
          [
            97.5,
            -71.0,
            -72
          ]
        ]
      },
      {
        "name": "Sleeve L2-2",
        "volume": 235.90690474703797,
        "bounds": [
          [
            89.5,
            -59.0,
            -80
          ],
          [
            97.5,
            -52.400000000000006,
            -72
          ]
        ]
      },
      {
        "name": "Washer L2-1",
        "volume": 98.57532348801374,
        "bounds": [
          [
            87.5,
            -78.6,
            -82
          ],
          [
            99.5,
            -77.6,
            -70
          ]
        ]
      },
      {
        "name": "Washer L2-2",
        "volume": 98.57532348801374,
        "bounds": [
          [
            87.5,
            -52.4,
            -82
          ],
          [
            99.5,
            -51.4,
            -70
          ]
        ]
      },
      {
        "name": "Nut L2",
        "volume": 139.56616372109337,
        "bounds": [
          [
            89.45854811567261,
            -51.4,
            -79.5
          ],
          [
            97.54145188432739,
            -46.4,
            -72.5
          ]
        ]
      },
      {
        "name": "Bolt R1",
        "volume": 574.275439943321,
        "bounds": [
          [
            82.5,
            47.4,
            -109.5
          ],
          [
            89.5,
            86.4,
            -102.5
          ]
        ]
      },
      {
        "name": "Sleeve R1-1",
        "volume": 235.90690474703797,
        "bounds": [
          [
            82,
            52.400000000000006,
            -110
          ],
          [
            90,
            59.0,
            -102
          ]
        ]
      },
      {
        "name": "Sleeve R1-2",
        "volume": 235.90690474703797,
        "bounds": [
          [
            82,
            71.0,
            -110
          ],
          [
            90,
            77.6,
            -102
          ]
        ]
      },
      {
        "name": "Washer R1-1",
        "volume": 98.57532348801374,
        "bounds": [
          [
            80,
            51.4,
            -112
          ],
          [
            92,
            52.4,
            -100
          ]
        ]
      },
      {
        "name": "Washer R1-2",
        "volume": 98.57532348801374,
        "bounds": [
          [
            80,
            77.6,
            -112
          ],
          [
            92,
            78.6,
            -100
          ]
        ]
      },
      {
        "name": "Nut R1",
        "volume": 139.56616372109337,
        "bounds": [
          [
            81.95854811567261,
            78.6,
            -109.5
          ],
          [
            90.04145188432739,
            83.6,
            -102.5
          ]
        ]
      },
      {
        "name": "Bolt R2",
        "volume": 574.275439943321,
        "bounds": [
          [
            90.0,
            47.4,
            -79.5
          ],
          [
            97.0,
            86.4,
            -72.5
          ]
        ]
      },
      {
        "name": "Sleeve R2-1",
        "volume": 235.90690474703797,
        "bounds": [
          [
            89.5,
            52.400000000000006,
            -80
          ],
          [
            97.5,
            59.0,
            -72
          ]
        ]
      },
      {
        "name": "Sleeve R2-2",
        "volume": 235.90690474703797,
        "bounds": [
          [
            89.5,
            71.0,
            -80
          ],
          [
            97.5,
            77.6,
            -72
          ]
        ]
      },
      {
        "name": "Washer R2-1",
        "volume": 98.57532348801374,
        "bounds": [
          [
            87.5,
            51.4,
            -82
          ],
          [
            99.5,
            52.4,
            -70
          ]
        ]
      },
      {
        "name": "Washer R2-2",
        "volume": 98.57532348801374,
        "bounds": [
          [
            87.5,
            77.6,
            -82
          ],
          [
            99.5,
            78.6,
            -70
          ]
        ]
      },
      {
        "name": "Nut R2",
        "volume": 139.56616372109337,
        "bounds": [
          [
            89.45854811567261,
            78.6,
            -79.5
          ],
          [
            97.54145188432739,
            83.6,
            -72.5
          ]
        ]
      }
    ]
  },
  "measured": {
    "solids": 31,
    "parts": [
      {
        "volume": 104208.89154206033,
        "bounds": [
          [
            9.659663370269374,
            -71.0,
            -120.0
          ],
          [
            140.0,
            -59.0,
            3.1
          ]
        ]
      },
      {
        "volume": 104208.89154206033,
        "bounds": [
          [
            9.659663370269374,
            59.0,
            -120.0
          ],
          [
            140.0,
            71.0,
            3.1
          ]
        ]
      },
      {
        "volume": 56332.33970762913,
        "bounds": [
          [
            2.0,
            -77.3,
            -138.0
          ],
          [
            113.0,
            -55.699999999999996,
            -36.0
          ]
        ]
      },
      {
        "volume": 56332.33970762913,
        "bounds": [
          [
            2.0,
            52.7,
            -138.0
          ],
          [
            113.0,
            74.30000000000001,
            -36.0
          ]
        ]
      },
      {
        "volume": 48255.076453511494,
        "bounds": [
          [
            2.0,
            -58.7,
            -138.0
          ],
          [
            113.0,
            -52.7,
            -36.0
          ]
        ]
      },
      {
        "volume": 48255.076453511494,
        "bounds": [
          [
            2.0,
            71.3,
            -138.0
          ],
          [
            113.0,
            77.3,
            -36.0
          ]
        ]
      },
      {
        "volume": 232926.6102179147,
        "bounds": [
          [
            6.0,
            -110.0,
            -4.440892098500626e-16
          ],
          [
            160.0,
            110.0,
            10.0
          ]
        ]
      },
      {
        "volume": 574.2754399433236,
        "bounds": [
          [
            82.5,
            -82.6,
            -109.5
          ],
          [
            89.5,
            -43.599999999999994,
            -102.5
          ]
        ]
      },
      {
        "volume": 235.9069047470379,
        "bounds": [
          [
            82.0,
            -77.6,
            -110.0
          ],
          [
            90.0,
            -71.0,
            -102.0
          ]
        ]
      },
      {
        "volume": 98.57532348801372,
        "bounds": [
          [
            80.0,
            -78.6,
            -112.0
          ],
          [
            92.0,
            -77.6,
            -100.0
          ]
        ]
      },
      {
        "volume": 139.5661637210909,
        "bounds": [
          [
            81.958548115673,
            -51.4,
            -109.5
          ],
          [
            90.041451884327,
            -46.4,
            -102.5
          ]
        ]
      },
      {
        "volume": 235.9069047470379,
        "bounds": [
          [
            82.0,
            -59.0,
            -110.0
          ],
          [
            90.0,
            -52.400000000000006,
            -102.0
          ]
        ]
      },
      {
        "volume": 98.57532348801372,
        "bounds": [
          [
            80.0,
            -52.4,
            -112.0
          ],
          [
            92.0,
            -51.4,
            -100.0
          ]
        ]
      },
      {
        "volume": 574.2754399433236,
        "bounds": [
          [
            90.0,
            -82.6,
            -79.5
          ],
          [
            97.0,
            -43.599999999999994,
            -72.5
          ]
        ]
      },
      {
        "volume": 235.9069047470379,
        "bounds": [
          [
            89.5,
            -77.6,
            -80.0
          ],
          [
            97.5,
            -71.0,
            -72.0
          ]
        ]
      },
      {
        "volume": 235.9069047470379,
        "bounds": [
          [
            89.5,
            -59.0,
            -80.0
          ],
          [
            97.5,
            -52.400000000000006,
            -72.0
          ]
        ]
      },
      {
        "volume": 98.57532348801372,
        "bounds": [
          [
            87.5,
            -78.6,
            -82.0
          ],
          [
            99.5,
            -77.6,
            -70.0
          ]
        ]
      },
      {
        "volume": 98.57532348801372,
        "bounds": [
          [
            87.5,
            -52.4,
            -82.0
          ],
          [
            99.5,
            -51.4,
            -70.0
          ]
        ]
      },
      {
        "volume": 139.5661637210909,
        "bounds": [
          [
            89.458548115673,
            -51.4,
            -79.5
          ],
          [
            97.541451884327,
            -46.4,
            -72.5
          ]
        ]
      },
      {
        "volume": 574.2754399433236,
        "bounds": [
          [
            82.5,
            47.4,
            -109.5
          ],
          [
            89.5,
            86.4,
            -102.5
          ]
        ]
      },
      {
        "volume": 235.9069047470379,
        "bounds": [
          [
            82.0,
            52.400000000000006,
            -110.0
          ],
          [
            90.0,
            59.0,
            -102.0
          ]
        ]
      },
      {
        "volume": 235.9069047470379,
        "bounds": [
          [
            82.0,
            71.0,
            -110.0
          ],
          [
            90.0,
            77.6,
            -102.0
          ]
        ]
      },
      {
        "volume": 98.57532348801372,
        "bounds": [
          [
            80.0,
            51.4,
            -112.0
          ],
          [
            92.0,
            52.4,
            -100.0
          ]
        ]
      },
      {
        "volume": 98.57532348801372,
        "bounds": [
          [
            80.0,
            77.6,
            -112.0
          ],
          [
            92.0,
            78.6,
            -100.0
          ]
        ]
      },
      {
        "volume": 139.5661637210909,
        "bounds": [
          [
            81.958548115673,
            78.6,
            -109.5
          ],
          [
            90.041451884327,
            83.6,
            -102.5
          ]
        ]
      },
      {
        "volume": 574.2754399433236,
        "bounds": [
          [
            90.0,
            47.4,
            -79.5
          ],
          [
            97.0,
            86.4,
            -72.5
          ]
        ]
      },
      {
        "volume": 235.9069047470379,
        "bounds": [
          [
            89.5,
            52.400000000000006,
            -80.0
          ],
          [
            97.5,
            59.0,
            -72.0
          ]
        ]
      },
      {
        "volume": 235.9069047470379,
        "bounds": [
          [
            89.5,
            71.0,
            -80.0
          ],
          [
            97.5,
            77.6,
            -72.0
          ]
        ]
      },
      {
        "volume": 98.57532348801372,
        "bounds": [
          [
            87.5,
            51.4,
            -82.0
          ],
          [
            99.5,
            52.4,
            -70.0
          ]
        ]
      },
      {
        "volume": 98.57532348801372,
        "bounds": [
          [
            87.5,
            77.6,
            -82.0
          ],
          [
            99.5,
            78.6,
            -70.0
          ]
        ]
      },
      {
        "volume": 139.5661637210909,
        "bounds": [
          [
            89.458548115673,
            78.6,
            -79.5
          ],
          [
            97.541451884327,
            83.6,
            -72.5
          ]
        ]
      }
    ],
    "volume": 656050.4498648547,
    "bounds": [
      [
        2.0,
        -110.0,
        -138.0
      ],
      [
        160.0,
        110.0,
        10.0
      ]
    ]
  },
  "step_volume": 656050.4498648543,
  "step_fixed_volume": 656050.4498648545,
  "step_integration_error": 2.3529174142470714e-15,
  "problem": null,
  "assertions": []
}
```

### Individual assembly solids and interference

```json
{
  "expected": [
    {
      "name": "Support L",
      "volume": 104208.89154204,
      "bounds": [
        [
          9.65966337,
          -71,
          -120
        ],
        [
          140,
          -59,
          3.1
        ]
      ]
    },
    {
      "name": "Housing L",
      "volume": 56332.3397076,
      "bounds": [
        [
          2.0,
          -77.3,
          -138
        ],
        [
          113.0,
          -55.699999999999996,
          -36
        ]
      ]
    },
    {
      "name": "Cover L",
      "volume": 48255.07645349,
      "bounds": [
        [
          2.0,
          -58.7,
          -138
        ],
        [
          113.0,
          -52.7,
          -36
        ]
      ]
    },
    {
      "name": "Support R",
      "volume": 104208.89154204,
      "bounds": [
        [
          9.65966337,
          59,
          -120
        ],
        [
          140,
          71,
          3.1
        ]
      ]
    },
    {
      "name": "Housing R",
      "volume": 56332.3397076,
      "bounds": [
        [
          2.0,
          52.7,
          -138
        ],
        [
          113.0,
          74.30000000000001,
          -36
        ]
      ]
    },
    {
      "name": "Cover R",
      "volume": 48255.07645349,
      "bounds": [
        [
          2.0,
          71.3,
          -138
        ],
        [
          113.0,
          77.3,
          -36
        ]
      ]
    },
    {
      "name": "Tray",
      "volume": 232926.61021791,
      "bounds": [
        [
          6,
          -110,
          0
        ],
        [
          160,
          110,
          10
        ]
      ]
    },
    {
      "name": "Bolt L1",
      "volume": 574.275439943321,
      "bounds": [
        [
          82.5,
          -82.6,
          -109.5
        ],
        [
          89.5,
          -43.599999999999994,
          -102.5
        ]
      ]
    },
    {
      "name": "Sleeve L1-1",
      "volume": 235.90690474703797,
      "bounds": [
        [
          82,
          -77.6,
          -110
        ],
        [
          90,
          -71.0,
          -102
        ]
      ]
    },
    {
      "name": "Sleeve L1-2",
      "volume": 235.90690474703797,
      "bounds": [
        [
          82,
          -59.0,
          -110
        ],
        [
          90,
          -52.400000000000006,
          -102
        ]
      ]
    },
    {
      "name": "Washer L1-1",
      "volume": 98.57532348801374,
      "bounds": [
        [
          80,
          -78.6,
          -112
        ],
        [
          92,
          -77.6,
          -100
        ]
      ]
    },
    {
      "name": "Washer L1-2",
      "volume": 98.57532348801374,
      "bounds": [
        [
          80,
          -52.4,
          -112
        ],
        [
          92,
          -51.4,
          -100
        ]
      ]
    },
    {
      "name": "Nut L1",
      "volume": 139.56616372109337,
      "bounds": [
        [
          81.95854811567261,
          -51.4,
          -109.5
        ],
        [
          90.04145188432739,
          -46.4,
          -102.5
        ]
      ]
    },
    {
      "name": "Bolt L2",
      "volume": 574.275439943321,
      "bounds": [
        [
          90.0,
          -82.6,
          -79.5
        ],
        [
          97.0,
          -43.599999999999994,
          -72.5
        ]
      ]
    },
    {
      "name": "Sleeve L2-1",
      "volume": 235.90690474703797,
      "bounds": [
        [
          89.5,
          -77.6,
          -80
        ],
        [
          97.5,
          -71.0,
          -72
        ]
      ]
    },
    {
      "name": "Sleeve L2-2",
      "volume": 235.90690474703797,
      "bounds": [
        [
          89.5,
          -59.0,
          -80
        ],
        [
          97.5,
          -52.400000000000006,
          -72
        ]
      ]
    },
    {
      "name": "Washer L2-1",
      "volume": 98.57532348801374,
      "bounds": [
        [
          87.5,
          -78.6,
          -82
        ],
        [
          99.5,
          -77.6,
          -70
        ]
      ]
    },
    {
      "name": "Washer L2-2",
      "volume": 98.57532348801374,
      "bounds": [
        [
          87.5,
          -52.4,
          -82
        ],
        [
          99.5,
          -51.4,
          -70
        ]
      ]
    },
    {
      "name": "Nut L2",
      "volume": 139.56616372109337,
      "bounds": [
        [
          89.45854811567261,
          -51.4,
          -79.5
        ],
        [
          97.54145188432739,
          -46.4,
          -72.5
        ]
      ]
    },
    {
      "name": "Bolt R1",
      "volume": 574.275439943321,
      "bounds": [
        [
          82.5,
          47.4,
          -109.5
        ],
        [
          89.5,
          86.4,
          -102.5
        ]
      ]
    },
    {
      "name": "Sleeve R1-1",
      "volume": 235.90690474703797,
      "bounds": [
        [
          82,
          52.400000000000006,
          -110
        ],
        [
          90,
          59.0,
          -102
        ]
      ]
    },
    {
      "name": "Sleeve R1-2",
      "volume": 235.90690474703797,
      "bounds": [
        [
          82,
          71.0,
          -110
        ],
        [
          90,
          77.6,
          -102
        ]
      ]
    },
    {
      "name": "Washer R1-1",
      "volume": 98.57532348801374,
      "bounds": [
        [
          80,
          51.4,
          -112
        ],
        [
          92,
          52.4,
          -100
        ]
      ]
    },
    {
      "name": "Washer R1-2",
      "volume": 98.57532348801374,
      "bounds": [
        [
          80,
          77.6,
          -112
        ],
        [
          92,
          78.6,
          -100
        ]
      ]
    },
    {
      "name": "Nut R1",
      "volume": 139.56616372109337,
      "bounds": [
        [
          81.95854811567261,
          78.6,
          -109.5
        ],
        [
          90.04145188432739,
          83.6,
          -102.5
        ]
      ]
    },
    {
      "name": "Bolt R2",
      "volume": 574.275439943321,
      "bounds": [
        [
          90.0,
          47.4,
          -79.5
        ],
        [
          97.0,
          86.4,
          -72.5
        ]
      ]
    },
    {
      "name": "Sleeve R2-1",
      "volume": 235.90690474703797,
      "bounds": [
        [
          89.5,
          52.400000000000006,
          -80
        ],
        [
          97.5,
          59.0,
          -72
        ]
      ]
    },
    {
      "name": "Sleeve R2-2",
      "volume": 235.90690474703797,
      "bounds": [
        [
          89.5,
          71.0,
          -80
        ],
        [
          97.5,
          77.6,
          -72
        ]
      ]
    },
    {
      "name": "Washer R2-1",
      "volume": 98.57532348801374,
      "bounds": [
        [
          87.5,
          51.4,
          -82
        ],
        [
          99.5,
          52.4,
          -70
        ]
      ]
    },
    {
      "name": "Washer R2-2",
      "volume": 98.57532348801374,
      "bounds": [
        [
          87.5,
          77.6,
          -82
        ],
        [
          99.5,
          78.6,
          -70
        ]
      ]
    },
    {
      "name": "Nut R2",
      "volume": 139.56616372109337,
      "bounds": [
        [
          89.45854811567261,
          78.6,
          -79.5
        ],
        [
          97.54145188432739,
          83.6,
          -72.5
        ]
      ]
    }
  ],
  "native": [
    {
      "volume": 104208.89154206033,
      "bounds": [
        [
          9.659663370269374,
          -71.0,
          -120.0
        ],
        [
          140.0,
          -59.0,
          3.1
        ]
      ]
    },
    {
      "volume": 104208.89154206033,
      "bounds": [
        [
          9.659663370269374,
          59.0,
          -120.0
        ],
        [
          140.0,
          71.0,
          3.1
        ]
      ]
    },
    {
      "volume": 56332.33970762913,
      "bounds": [
        [
          2.0,
          -77.3,
          -138.0
        ],
        [
          113.0,
          -55.699999999999996,
          -36.0
        ]
      ]
    },
    {
      "volume": 56332.33970762913,
      "bounds": [
        [
          2.0,
          52.7,
          -138.0
        ],
        [
          113.0,
          74.30000000000001,
          -36.0
        ]
      ]
    },
    {
      "volume": 48255.076453511494,
      "bounds": [
        [
          2.0,
          -58.7,
          -138.0
        ],
        [
          113.0,
          -52.7,
          -36.0
        ]
      ]
    },
    {
      "volume": 48255.076453511494,
      "bounds": [
        [
          2.0,
          71.3,
          -138.0
        ],
        [
          113.0,
          77.3,
          -36.0
        ]
      ]
    },
    {
      "volume": 232926.6102179147,
      "bounds": [
        [
          6.0,
          -110.0,
          -4.440892098500626e-16
        ],
        [
          160.0,
          110.0,
          10.0
        ]
      ]
    },
    {
      "volume": 574.2754399433236,
      "bounds": [
        [
          82.5,
          -82.6,
          -109.5
        ],
        [
          89.5,
          -43.599999999999994,
          -102.5
        ]
      ]
    },
    {
      "volume": 235.9069047470379,
      "bounds": [
        [
          82.0,
          -77.6,
          -110.0
        ],
        [
          90.0,
          -71.0,
          -102.0
        ]
      ]
    },
    {
      "volume": 98.57532348801372,
      "bounds": [
        [
          80.0,
          -78.6,
          -112.0
        ],
        [
          92.0,
          -77.6,
          -100.0
        ]
      ]
    },
    {
      "volume": 139.5661637210909,
      "bounds": [
        [
          81.958548115673,
          -51.4,
          -109.5
        ],
        [
          90.041451884327,
          -46.4,
          -102.5
        ]
      ]
    },
    {
      "volume": 235.9069047470379,
      "bounds": [
        [
          82.0,
          -59.0,
          -110.0
        ],
        [
          90.0,
          -52.400000000000006,
          -102.0
        ]
      ]
    },
    {
      "volume": 98.57532348801372,
      "bounds": [
        [
          80.0,
          -52.4,
          -112.0
        ],
        [
          92.0,
          -51.4,
          -100.0
        ]
      ]
    },
    {
      "volume": 574.2754399433236,
      "bounds": [
        [
          90.0,
          -82.6,
          -79.5
        ],
        [
          97.0,
          -43.599999999999994,
          -72.5
        ]
      ]
    },
    {
      "volume": 235.9069047470379,
      "bounds": [
        [
          89.5,
          -77.6,
          -80.0
        ],
        [
          97.5,
          -71.0,
          -72.0
        ]
      ]
    },
    {
      "volume": 235.9069047470379,
      "bounds": [
        [
          89.5,
          -59.0,
          -80.0
        ],
        [
          97.5,
          -52.400000000000006,
          -72.0
        ]
      ]
    },
    {
      "volume": 98.57532348801372,
      "bounds": [
        [
          87.5,
          -78.6,
          -82.0
        ],
        [
          99.5,
          -77.6,
          -70.0
        ]
      ]
    },
    {
      "volume": 98.57532348801372,
      "bounds": [
        [
          87.5,
          -52.4,
          -82.0
        ],
        [
          99.5,
          -51.4,
          -70.0
        ]
      ]
    },
    {
      "volume": 139.5661637210909,
      "bounds": [
        [
          89.458548115673,
          -51.4,
          -79.5
        ],
        [
          97.541451884327,
          -46.4,
          -72.5
        ]
      ]
    },
    {
      "volume": 574.2754399433236,
      "bounds": [
        [
          82.5,
          47.4,
          -109.5
        ],
        [
          89.5,
          86.4,
          -102.5
        ]
      ]
    },
    {
      "volume": 235.9069047470379,
      "bounds": [
        [
          82.0,
          52.400000000000006,
          -110.0
        ],
        [
          90.0,
          59.0,
          -102.0
        ]
      ]
    },
    {
      "volume": 235.9069047470379,
      "bounds": [
        [
          82.0,
          71.0,
          -110.0
        ],
        [
          90.0,
          77.6,
          -102.0
        ]
      ]
    },
    {
      "volume": 98.57532348801372,
      "bounds": [
        [
          80.0,
          51.4,
          -112.0
        ],
        [
          92.0,
          52.4,
          -100.0
        ]
      ]
    },
    {
      "volume": 98.57532348801372,
      "bounds": [
        [
          80.0,
          77.6,
          -112.0
        ],
        [
          92.0,
          78.6,
          -100.0
        ]
      ]
    },
    {
      "volume": 139.5661637210909,
      "bounds": [
        [
          81.958548115673,
          78.6,
          -109.5
        ],
        [
          90.041451884327,
          83.6,
          -102.5
        ]
      ]
    },
    {
      "volume": 574.2754399433236,
      "bounds": [
        [
          90.0,
          47.4,
          -79.5
        ],
        [
          97.0,
          86.4,
          -72.5
        ]
      ]
    },
    {
      "volume": 235.9069047470379,
      "bounds": [
        [
          89.5,
          52.400000000000006,
          -80.0
        ],
        [
          97.5,
          59.0,
          -72.0
        ]
      ]
    },
    {
      "volume": 235.9069047470379,
      "bounds": [
        [
          89.5,
          71.0,
          -80.0
        ],
        [
          97.5,
          77.6,
          -72.0
        ]
      ]
    },
    {
      "volume": 98.57532348801372,
      "bounds": [
        [
          87.5,
          51.4,
          -82.0
        ],
        [
          99.5,
          52.4,
          -70.0
        ]
      ]
    },
    {
      "volume": 98.57532348801372,
      "bounds": [
        [
          87.5,
          77.6,
          -82.0
        ],
        [
          99.5,
          78.6,
          -70.0
        ]
      ]
    },
    {
      "volume": 139.5661637210909,
      "bounds": [
        [
          89.458548115673,
          78.6,
          -79.5
        ],
        [
          97.541451884327,
          83.6,
          -72.5
        ]
      ]
    }
  ],
  "step": [
    {
      "volume": 104208.89154206043,
      "bounds": [
        [
          9.659663370269374,
          -71.0,
          -120.0
        ],
        [
          140.0,
          -59.0,
          3.1
        ]
      ]
    },
    {
      "volume": 104208.89154206043,
      "bounds": [
        [
          9.659663370269374,
          59.0,
          -120.0
        ],
        [
          140.0,
          71.0,
          3.1
        ]
      ]
    },
    {
      "volume": 56332.33970762914,
      "bounds": [
        [
          2.0,
          -77.3,
          -138.0
        ],
        [
          113.0,
          -55.699999999999996,
          -35.999999999999986
        ]
      ]
    },
    {
      "volume": 56332.33970762914,
      "bounds": [
        [
          2.0,
          52.7,
          -138.0
        ],
        [
          113.0,
          74.30000000000001,
          -35.999999999999986
        ]
      ]
    },
    {
      "volume": 48255.0764535115,
      "bounds": [
        [
          1.9999999999999951,
          -58.7,
          -138.0
        ],
        [
          113.0,
          -52.7,
          -35.999999999999986
        ]
      ]
    },
    {
      "volume": 48255.07645351151,
      "bounds": [
        [
          1.9999999999999951,
          71.3,
          -138.0
        ],
        [
          113.0,
          77.3,
          -35.999999999999986
        ]
      ]
    },
    {
      "volume": 232926.61021791457,
      "bounds": [
        [
          6.0,
          -110.0,
          -3.651223948496707e-15
        ],
        [
          160.0,
          110.0,
          10.0
        ]
      ]
    },
    {
      "volume": 574.2754399433232,
      "bounds": [
        [
          82.5,
          -82.6,
          -109.5
        ],
        [
          89.5,
          -43.599999999999994,
          -102.5
        ]
      ]
    },
    {
      "volume": 235.9069047470378,
      "bounds": [
        [
          82.0,
          -77.6,
          -110.0
        ],
        [
          90.0,
          -71.0,
          -102.0
        ]
      ]
    },
    {
      "volume": 98.57532348801372,
      "bounds": [
        [
          80.0,
          -78.6,
          -112.0
        ],
        [
          92.0,
          -77.6,
          -100.0
        ]
      ]
    },
    {
      "volume": 139.5661637210909,
      "bounds": [
        [
          81.958548115673,
          -51.4,
          -109.5
        ],
        [
          90.041451884327,
          -46.4,
          -102.5
        ]
      ]
    },
    {
      "volume": 235.90690474703786,
      "bounds": [
        [
          82.0,
          -59.0,
          -110.0
        ],
        [
          90.0,
          -52.4,
          -102.0
        ]
      ]
    },
    {
      "volume": 98.57532348801371,
      "bounds": [
        [
          80.0,
          -52.4,
          -112.0
        ],
        [
          92.0,
          -51.4,
          -100.0
        ]
      ]
    },
    {
      "volume": 574.2754399433235,
      "bounds": [
        [
          90.0,
          -82.6,
          -79.5
        ],
        [
          97.0,
          -43.599999999999994,
          -72.5
        ]
      ]
    },
    {
      "volume": 235.9069047470378,
      "bounds": [
        [
          89.5,
          -77.6,
          -80.0
        ],
        [
          97.5,
          -71.0,
          -72.0
        ]
      ]
    },
    {
      "volume": 235.90690474703786,
      "bounds": [
        [
          89.5,
          -59.0,
          -80.0
        ],
        [
          97.5,
          -52.4,
          -72.0
        ]
      ]
    },
    {
      "volume": 98.57532348801374,
      "bounds": [
        [
          87.5,
          -78.6,
          -82.0
        ],
        [
          99.5,
          -77.6,
          -70.0
        ]
      ]
    },
    {
      "volume": 98.57532348801372,
      "bounds": [
        [
          87.5,
          -52.4,
          -82.0
        ],
        [
          99.5,
          -51.4,
          -70.0
        ]
      ]
    },
    {
      "volume": 139.5661637210909,
      "bounds": [
        [
          89.458548115673,
          -51.4,
          -79.5
        ],
        [
          97.541451884327,
          -46.4,
          -72.5
        ]
      ]
    },
    {
      "volume": 574.2754399433234,
      "bounds": [
        [
          82.5,
          47.4,
          -109.5
        ],
        [
          89.5,
          86.4,
          -102.5
        ]
      ]
    },
    {
      "volume": 235.90690474703786,
      "bounds": [
        [
          82.0,
          52.400000000000006,
          -110.0
        ],
        [
          90.0,
          59.00000000000001,
          -102.0
        ]
      ]
    },
    {
      "volume": 235.9069047470378,
      "bounds": [
        [
          82.0,
          71.0,
          -110.0
        ],
        [
          90.0,
          77.6,
          -102.0
        ]
      ]
    },
    {
      "volume": 98.57532348801372,
      "bounds": [
        [
          80.0,
          51.4,
          -112.0
        ],
        [
          92.0,
          52.4,
          -100.0
        ]
      ]
    },
    {
      "volume": 98.57532348801371,
      "bounds": [
        [
          80.0,
          77.6,
          -112.0
        ],
        [
          92.0,
          78.6,
          -100.0
        ]
      ]
    },
    {
      "volume": 139.56616372109096,
      "bounds": [
        [
          81.958548115673,
          78.6,
          -109.5
        ],
        [
          90.041451884327,
          83.6,
          -102.5
        ]
      ]
    },
    {
      "volume": 574.2754399433236,
      "bounds": [
        [
          90.0,
          47.4,
          -79.5
        ],
        [
          97.0,
          86.4,
          -72.5
        ]
      ]
    },
    {
      "volume": 235.90690474703786,
      "bounds": [
        [
          89.5,
          52.400000000000006,
          -80.0
        ],
        [
          97.5,
          59.00000000000001,
          -72.0
        ]
      ]
    },
    {
      "volume": 235.9069047470378,
      "bounds": [
        [
          89.5,
          71.0,
          -80.0
        ],
        [
          97.5,
          77.6,
          -72.0
        ]
      ]
    },
    {
      "volume": 98.57532348801374,
      "bounds": [
        [
          87.5,
          51.4,
          -82.0
        ],
        [
          99.5,
          52.4,
          -70.0
        ]
      ]
    },
    {
      "volume": 98.57532348801372,
      "bounds": [
        [
          87.5,
          77.6,
          -82.0
        ],
        [
          99.5,
          78.6,
          -70.0
        ]
      ]
    },
    {
      "volume": 139.56616372109093,
      "bounds": [
        [
          89.458548115673,
          78.6,
          -79.5
        ],
        [
          97.541451884327,
          83.6,
          -72.5
        ]
      ]
    }
  ],
  "overlaps": [
    {
      "first": 1,
      "second": 2,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 3,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 4,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 5,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 6,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 7,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 8,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 9,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 10,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 11,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 12,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 13,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 14,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 15,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 16,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 17,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 18,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 19,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 20,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 21,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 22,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 23,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 24,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 25,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 26,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 27,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 28,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 29,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 3,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 4,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 5,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 6,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 7,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 8,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 9,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 10,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 11,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 12,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 13,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 14,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 15,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 16,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 17,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 18,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 19,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 20,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 21,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 22,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 23,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 24,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 25,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 26,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 27,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 28,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 29,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 4,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 5,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 6,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 7,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 8,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 9,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 10,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 11,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 12,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 13,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 14,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 15,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 16,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 17,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 18,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 19,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 20,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 21,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 22,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 23,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 24,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 25,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 26,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 27,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 28,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 29,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 5,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 6,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 7,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 8,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 9,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 10,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 11,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 12,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 13,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 14,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 15,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 16,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 17,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 18,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 19,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 20,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 21,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 22,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 23,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 24,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 25,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 26,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 27,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 28,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 29,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 5,
      "second": 6,
      "volume": 0.0
    },
    {
      "first": 5,
      "second": 7,
      "volume": 0.0
    },
    {
      "first": 5,
      "second": 8,
      "volume": 0.0
    },
    {
      "first": 5,
      "second": 9,
      "volume": 0.0
    },
    {
      "first": 5,
      "second": 10,
      "volume": 0.0
    },
    {
      "first": 5,
      "second": 11,
      "volume": 0.0
    },
    {
      "first": 5,
      "second": 12,
      "volume": 0.0
    },
    {
      "first": 5,
      "second": 13,
      "volume": 0.0
    },
    {
      "first": 5,
      "second": 14,
      "volume": 0.0
    },
    {
      "first": 5,
      "second": 15,
      "volume": 0.0
    },
    {
      "first": 5,
      "second": 16,
      "volume": 0.0
    },
    {
      "first": 5,
      "second": 17,
      "volume": 0.0
    },
    {
      "first": 5,
      "second": 18,
      "volume": 0.0
    },
    {
      "first": 5,
      "second": 19,
      "volume": 0.0
    },
    {
      "first": 5,
      "second": 20,
      "volume": 0.0
    },
    {
      "first": 5,
      "second": 21,
      "volume": 0.0
    },
    {
      "first": 5,
      "second": 22,
      "volume": 0.0
    },
    {
      "first": 5,
      "second": 23,
      "volume": 0.0
    },
    {
      "first": 5,
      "second": 24,
      "volume": 0.0
    },
    {
      "first": 5,
      "second": 25,
      "volume": 0.0
    },
    {
      "first": 5,
      "second": 26,
      "volume": 0.0
    },
    {
      "first": 5,
      "second": 27,
      "volume": 0.0
    },
    {
      "first": 5,
      "second": 28,
      "volume": 0.0
    },
    {
      "first": 5,
      "second": 29,
      "volume": 0.0
    },
    {
      "first": 5,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 5,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 6,
      "second": 7,
      "volume": 0.0
    },
    {
      "first": 6,
      "second": 8,
      "volume": 0.0
    },
    {
      "first": 6,
      "second": 9,
      "volume": 0.0
    },
    {
      "first": 6,
      "second": 10,
      "volume": 0.0
    },
    {
      "first": 6,
      "second": 11,
      "volume": 0.0
    },
    {
      "first": 6,
      "second": 12,
      "volume": 0.0
    },
    {
      "first": 6,
      "second": 13,
      "volume": 0.0
    },
    {
      "first": 6,
      "second": 14,
      "volume": 0.0
    },
    {
      "first": 6,
      "second": 15,
      "volume": 0.0
    },
    {
      "first": 6,
      "second": 16,
      "volume": 0.0
    },
    {
      "first": 6,
      "second": 17,
      "volume": 0.0
    },
    {
      "first": 6,
      "second": 18,
      "volume": 0.0
    },
    {
      "first": 6,
      "second": 19,
      "volume": 0.0
    },
    {
      "first": 6,
      "second": 20,
      "volume": 0.0
    },
    {
      "first": 6,
      "second": 21,
      "volume": 0.0
    },
    {
      "first": 6,
      "second": 22,
      "volume": 0.0
    },
    {
      "first": 6,
      "second": 23,
      "volume": 0.0
    },
    {
      "first": 6,
      "second": 24,
      "volume": 0.0
    },
    {
      "first": 6,
      "second": 25,
      "volume": 0.0
    },
    {
      "first": 6,
      "second": 26,
      "volume": 0.0
    },
    {
      "first": 6,
      "second": 27,
      "volume": 0.0
    },
    {
      "first": 6,
      "second": 28,
      "volume": 0.0
    },
    {
      "first": 6,
      "second": 29,
      "volume": 0.0
    },
    {
      "first": 6,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 6,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 7,
      "second": 8,
      "volume": 0.0
    },
    {
      "first": 7,
      "second": 9,
      "volume": 0.0
    },
    {
      "first": 7,
      "second": 10,
      "volume": 0.0
    },
    {
      "first": 7,
      "second": 11,
      "volume": 0.0
    },
    {
      "first": 7,
      "second": 12,
      "volume": 0.0
    },
    {
      "first": 7,
      "second": 13,
      "volume": 0.0
    },
    {
      "first": 7,
      "second": 14,
      "volume": 0.0
    },
    {
      "first": 7,
      "second": 15,
      "volume": 0.0
    },
    {
      "first": 7,
      "second": 16,
      "volume": 0.0
    },
    {
      "first": 7,
      "second": 17,
      "volume": 0.0
    },
    {
      "first": 7,
      "second": 18,
      "volume": 0.0
    },
    {
      "first": 7,
      "second": 19,
      "volume": 0.0
    },
    {
      "first": 7,
      "second": 20,
      "volume": 0.0
    },
    {
      "first": 7,
      "second": 21,
      "volume": 0.0
    },
    {
      "first": 7,
      "second": 22,
      "volume": 0.0
    },
    {
      "first": 7,
      "second": 23,
      "volume": 0.0
    },
    {
      "first": 7,
      "second": 24,
      "volume": 0.0
    },
    {
      "first": 7,
      "second": 25,
      "volume": 0.0
    },
    {
      "first": 7,
      "second": 26,
      "volume": 0.0
    },
    {
      "first": 7,
      "second": 27,
      "volume": 0.0
    },
    {
      "first": 7,
      "second": 28,
      "volume": 0.0
    },
    {
      "first": 7,
      "second": 29,
      "volume": 0.0
    },
    {
      "first": 7,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 7,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 8,
      "second": 9,
      "volume": 0.0
    },
    {
      "first": 8,
      "second": 10,
      "volume": 0.0
    },
    {
      "first": 8,
      "second": 11,
      "volume": 0.0
    },
    {
      "first": 8,
      "second": 12,
      "volume": 0.0
    },
    {
      "first": 8,
      "second": 13,
      "volume": 0.0
    },
    {
      "first": 8,
      "second": 14,
      "volume": 0.0
    },
    {
      "first": 8,
      "second": 15,
      "volume": 0.0
    },
    {
      "first": 8,
      "second": 16,
      "volume": 0.0
    },
    {
      "first": 8,
      "second": 17,
      "volume": 0.0
    },
    {
      "first": 8,
      "second": 18,
      "volume": 0.0
    },
    {
      "first": 8,
      "second": 19,
      "volume": 0.0
    },
    {
      "first": 8,
      "second": 20,
      "volume": 0.0
    },
    {
      "first": 8,
      "second": 21,
      "volume": 0.0
    },
    {
      "first": 8,
      "second": 22,
      "volume": 0.0
    },
    {
      "first": 8,
      "second": 23,
      "volume": 0.0
    },
    {
      "first": 8,
      "second": 24,
      "volume": 0.0
    },
    {
      "first": 8,
      "second": 25,
      "volume": 0.0
    },
    {
      "first": 8,
      "second": 26,
      "volume": 0.0
    },
    {
      "first": 8,
      "second": 27,
      "volume": 0.0
    },
    {
      "first": 8,
      "second": 28,
      "volume": 0.0
    },
    {
      "first": 8,
      "second": 29,
      "volume": 0.0
    },
    {
      "first": 8,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 8,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 9,
      "second": 10,
      "volume": 0.0
    },
    {
      "first": 9,
      "second": 11,
      "volume": 0.0
    },
    {
      "first": 9,
      "second": 12,
      "volume": 0.0
    },
    {
      "first": 9,
      "second": 13,
      "volume": 0.0
    },
    {
      "first": 9,
      "second": 14,
      "volume": 0.0
    },
    {
      "first": 9,
      "second": 15,
      "volume": 0.0
    },
    {
      "first": 9,
      "second": 16,
      "volume": 0.0
    },
    {
      "first": 9,
      "second": 17,
      "volume": 0.0
    },
    {
      "first": 9,
      "second": 18,
      "volume": 0.0
    },
    {
      "first": 9,
      "second": 19,
      "volume": 0.0
    },
    {
      "first": 9,
      "second": 20,
      "volume": 0.0
    },
    {
      "first": 9,
      "second": 21,
      "volume": 0.0
    },
    {
      "first": 9,
      "second": 22,
      "volume": 0.0
    },
    {
      "first": 9,
      "second": 23,
      "volume": 0.0
    },
    {
      "first": 9,
      "second": 24,
      "volume": 0.0
    },
    {
      "first": 9,
      "second": 25,
      "volume": 0.0
    },
    {
      "first": 9,
      "second": 26,
      "volume": 0.0
    },
    {
      "first": 9,
      "second": 27,
      "volume": 0.0
    },
    {
      "first": 9,
      "second": 28,
      "volume": 0.0
    },
    {
      "first": 9,
      "second": 29,
      "volume": 0.0
    },
    {
      "first": 9,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 9,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 10,
      "second": 11,
      "volume": 0.0
    },
    {
      "first": 10,
      "second": 12,
      "volume": 0.0
    },
    {
      "first": 10,
      "second": 13,
      "volume": 0.0
    },
    {
      "first": 10,
      "second": 14,
      "volume": 0.0
    },
    {
      "first": 10,
      "second": 15,
      "volume": 0.0
    },
    {
      "first": 10,
      "second": 16,
      "volume": 0.0
    },
    {
      "first": 10,
      "second": 17,
      "volume": 0.0
    },
    {
      "first": 10,
      "second": 18,
      "volume": 0.0
    },
    {
      "first": 10,
      "second": 19,
      "volume": 0.0
    },
    {
      "first": 10,
      "second": 20,
      "volume": 0.0
    },
    {
      "first": 10,
      "second": 21,
      "volume": 0.0
    },
    {
      "first": 10,
      "second": 22,
      "volume": 0.0
    },
    {
      "first": 10,
      "second": 23,
      "volume": 0.0
    },
    {
      "first": 10,
      "second": 24,
      "volume": 0.0
    },
    {
      "first": 10,
      "second": 25,
      "volume": 0.0
    },
    {
      "first": 10,
      "second": 26,
      "volume": 0.0
    },
    {
      "first": 10,
      "second": 27,
      "volume": 0.0
    },
    {
      "first": 10,
      "second": 28,
      "volume": 0.0
    },
    {
      "first": 10,
      "second": 29,
      "volume": 0.0
    },
    {
      "first": 10,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 10,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 11,
      "second": 12,
      "volume": 0.0
    },
    {
      "first": 11,
      "second": 13,
      "volume": 0.0
    },
    {
      "first": 11,
      "second": 14,
      "volume": 0.0
    },
    {
      "first": 11,
      "second": 15,
      "volume": 0.0
    },
    {
      "first": 11,
      "second": 16,
      "volume": 0.0
    },
    {
      "first": 11,
      "second": 17,
      "volume": 0.0
    },
    {
      "first": 11,
      "second": 18,
      "volume": 0.0
    },
    {
      "first": 11,
      "second": 19,
      "volume": 0.0
    },
    {
      "first": 11,
      "second": 20,
      "volume": 0.0
    },
    {
      "first": 11,
      "second": 21,
      "volume": 0.0
    },
    {
      "first": 11,
      "second": 22,
      "volume": 0.0
    },
    {
      "first": 11,
      "second": 23,
      "volume": 0.0
    },
    {
      "first": 11,
      "second": 24,
      "volume": 0.0
    },
    {
      "first": 11,
      "second": 25,
      "volume": 0.0
    },
    {
      "first": 11,
      "second": 26,
      "volume": 0.0
    },
    {
      "first": 11,
      "second": 27,
      "volume": 0.0
    },
    {
      "first": 11,
      "second": 28,
      "volume": 0.0
    },
    {
      "first": 11,
      "second": 29,
      "volume": 0.0
    },
    {
      "first": 11,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 11,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 12,
      "second": 13,
      "volume": 0.0
    },
    {
      "first": 12,
      "second": 14,
      "volume": 0.0
    },
    {
      "first": 12,
      "second": 15,
      "volume": 0.0
    },
    {
      "first": 12,
      "second": 16,
      "volume": 0.0
    },
    {
      "first": 12,
      "second": 17,
      "volume": 0.0
    },
    {
      "first": 12,
      "second": 18,
      "volume": 0.0
    },
    {
      "first": 12,
      "second": 19,
      "volume": 0.0
    },
    {
      "first": 12,
      "second": 20,
      "volume": 0.0
    },
    {
      "first": 12,
      "second": 21,
      "volume": 0.0
    },
    {
      "first": 12,
      "second": 22,
      "volume": 0.0
    },
    {
      "first": 12,
      "second": 23,
      "volume": 0.0
    },
    {
      "first": 12,
      "second": 24,
      "volume": 0.0
    },
    {
      "first": 12,
      "second": 25,
      "volume": 0.0
    },
    {
      "first": 12,
      "second": 26,
      "volume": 0.0
    },
    {
      "first": 12,
      "second": 27,
      "volume": 0.0
    },
    {
      "first": 12,
      "second": 28,
      "volume": 0.0
    },
    {
      "first": 12,
      "second": 29,
      "volume": 0.0
    },
    {
      "first": 12,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 12,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 13,
      "second": 14,
      "volume": 0.0
    },
    {
      "first": 13,
      "second": 15,
      "volume": 0.0
    },
    {
      "first": 13,
      "second": 16,
      "volume": 0.0
    },
    {
      "first": 13,
      "second": 17,
      "volume": 0.0
    },
    {
      "first": 13,
      "second": 18,
      "volume": 0.0
    },
    {
      "first": 13,
      "second": 19,
      "volume": 0.0
    },
    {
      "first": 13,
      "second": 20,
      "volume": 0.0
    },
    {
      "first": 13,
      "second": 21,
      "volume": 0.0
    },
    {
      "first": 13,
      "second": 22,
      "volume": 0.0
    },
    {
      "first": 13,
      "second": 23,
      "volume": 0.0
    },
    {
      "first": 13,
      "second": 24,
      "volume": 0.0
    },
    {
      "first": 13,
      "second": 25,
      "volume": 0.0
    },
    {
      "first": 13,
      "second": 26,
      "volume": 0.0
    },
    {
      "first": 13,
      "second": 27,
      "volume": 0.0
    },
    {
      "first": 13,
      "second": 28,
      "volume": 0.0
    },
    {
      "first": 13,
      "second": 29,
      "volume": 0.0
    },
    {
      "first": 13,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 13,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 14,
      "second": 15,
      "volume": 0.0
    },
    {
      "first": 14,
      "second": 16,
      "volume": 0.0
    },
    {
      "first": 14,
      "second": 17,
      "volume": 0.0
    },
    {
      "first": 14,
      "second": 18,
      "volume": 0.0
    },
    {
      "first": 14,
      "second": 19,
      "volume": 0.0
    },
    {
      "first": 14,
      "second": 20,
      "volume": 0.0
    },
    {
      "first": 14,
      "second": 21,
      "volume": 0.0
    },
    {
      "first": 14,
      "second": 22,
      "volume": 0.0
    },
    {
      "first": 14,
      "second": 23,
      "volume": 0.0
    },
    {
      "first": 14,
      "second": 24,
      "volume": 0.0
    },
    {
      "first": 14,
      "second": 25,
      "volume": 0.0
    },
    {
      "first": 14,
      "second": 26,
      "volume": 0.0
    },
    {
      "first": 14,
      "second": 27,
      "volume": 0.0
    },
    {
      "first": 14,
      "second": 28,
      "volume": 0.0
    },
    {
      "first": 14,
      "second": 29,
      "volume": 0.0
    },
    {
      "first": 14,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 14,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 15,
      "second": 16,
      "volume": 0.0
    },
    {
      "first": 15,
      "second": 17,
      "volume": 0.0
    },
    {
      "first": 15,
      "second": 18,
      "volume": 0.0
    },
    {
      "first": 15,
      "second": 19,
      "volume": 0.0
    },
    {
      "first": 15,
      "second": 20,
      "volume": 0.0
    },
    {
      "first": 15,
      "second": 21,
      "volume": 0.0
    },
    {
      "first": 15,
      "second": 22,
      "volume": 0.0
    },
    {
      "first": 15,
      "second": 23,
      "volume": 0.0
    },
    {
      "first": 15,
      "second": 24,
      "volume": 0.0
    },
    {
      "first": 15,
      "second": 25,
      "volume": 0.0
    },
    {
      "first": 15,
      "second": 26,
      "volume": 0.0
    },
    {
      "first": 15,
      "second": 27,
      "volume": 0.0
    },
    {
      "first": 15,
      "second": 28,
      "volume": 0.0
    },
    {
      "first": 15,
      "second": 29,
      "volume": 0.0
    },
    {
      "first": 15,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 15,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 16,
      "second": 17,
      "volume": 0.0
    },
    {
      "first": 16,
      "second": 18,
      "volume": 0.0
    },
    {
      "first": 16,
      "second": 19,
      "volume": 0.0
    },
    {
      "first": 16,
      "second": 20,
      "volume": 0.0
    },
    {
      "first": 16,
      "second": 21,
      "volume": 0.0
    },
    {
      "first": 16,
      "second": 22,
      "volume": 0.0
    },
    {
      "first": 16,
      "second": 23,
      "volume": 0.0
    },
    {
      "first": 16,
      "second": 24,
      "volume": 0.0
    },
    {
      "first": 16,
      "second": 25,
      "volume": 0.0
    },
    {
      "first": 16,
      "second": 26,
      "volume": 0.0
    },
    {
      "first": 16,
      "second": 27,
      "volume": 0.0
    },
    {
      "first": 16,
      "second": 28,
      "volume": 0.0
    },
    {
      "first": 16,
      "second": 29,
      "volume": 0.0
    },
    {
      "first": 16,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 16,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 17,
      "second": 18,
      "volume": 0.0
    },
    {
      "first": 17,
      "second": 19,
      "volume": 0.0
    },
    {
      "first": 17,
      "second": 20,
      "volume": 0.0
    },
    {
      "first": 17,
      "second": 21,
      "volume": 0.0
    },
    {
      "first": 17,
      "second": 22,
      "volume": 0.0
    },
    {
      "first": 17,
      "second": 23,
      "volume": 0.0
    },
    {
      "first": 17,
      "second": 24,
      "volume": 0.0
    },
    {
      "first": 17,
      "second": 25,
      "volume": 0.0
    },
    {
      "first": 17,
      "second": 26,
      "volume": 0.0
    },
    {
      "first": 17,
      "second": 27,
      "volume": 0.0
    },
    {
      "first": 17,
      "second": 28,
      "volume": 0.0
    },
    {
      "first": 17,
      "second": 29,
      "volume": 0.0
    },
    {
      "first": 17,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 17,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 18,
      "second": 19,
      "volume": 0.0
    },
    {
      "first": 18,
      "second": 20,
      "volume": 0.0
    },
    {
      "first": 18,
      "second": 21,
      "volume": 0.0
    },
    {
      "first": 18,
      "second": 22,
      "volume": 0.0
    },
    {
      "first": 18,
      "second": 23,
      "volume": 0.0
    },
    {
      "first": 18,
      "second": 24,
      "volume": 0.0
    },
    {
      "first": 18,
      "second": 25,
      "volume": 0.0
    },
    {
      "first": 18,
      "second": 26,
      "volume": 0.0
    },
    {
      "first": 18,
      "second": 27,
      "volume": 0.0
    },
    {
      "first": 18,
      "second": 28,
      "volume": 0.0
    },
    {
      "first": 18,
      "second": 29,
      "volume": 0.0
    },
    {
      "first": 18,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 18,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 19,
      "second": 20,
      "volume": 0.0
    },
    {
      "first": 19,
      "second": 21,
      "volume": 0.0
    },
    {
      "first": 19,
      "second": 22,
      "volume": 0.0
    },
    {
      "first": 19,
      "second": 23,
      "volume": 0.0
    },
    {
      "first": 19,
      "second": 24,
      "volume": 0.0
    },
    {
      "first": 19,
      "second": 25,
      "volume": 0.0
    },
    {
      "first": 19,
      "second": 26,
      "volume": 0.0
    },
    {
      "first": 19,
      "second": 27,
      "volume": 0.0
    },
    {
      "first": 19,
      "second": 28,
      "volume": 0.0
    },
    {
      "first": 19,
      "second": 29,
      "volume": 0.0
    },
    {
      "first": 19,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 19,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 20,
      "second": 21,
      "volume": 0.0
    },
    {
      "first": 20,
      "second": 22,
      "volume": 0.0
    },
    {
      "first": 20,
      "second": 23,
      "volume": 0.0
    },
    {
      "first": 20,
      "second": 24,
      "volume": 0.0
    },
    {
      "first": 20,
      "second": 25,
      "volume": 0.0
    },
    {
      "first": 20,
      "second": 26,
      "volume": 0.0
    },
    {
      "first": 20,
      "second": 27,
      "volume": 0.0
    },
    {
      "first": 20,
      "second": 28,
      "volume": 0.0
    },
    {
      "first": 20,
      "second": 29,
      "volume": 0.0
    },
    {
      "first": 20,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 20,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 21,
      "second": 22,
      "volume": 0.0
    },
    {
      "first": 21,
      "second": 23,
      "volume": 0.0
    },
    {
      "first": 21,
      "second": 24,
      "volume": 0.0
    },
    {
      "first": 21,
      "second": 25,
      "volume": 0.0
    },
    {
      "first": 21,
      "second": 26,
      "volume": 0.0
    },
    {
      "first": 21,
      "second": 27,
      "volume": 0.0
    },
    {
      "first": 21,
      "second": 28,
      "volume": 0.0
    },
    {
      "first": 21,
      "second": 29,
      "volume": 0.0
    },
    {
      "first": 21,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 21,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 22,
      "second": 23,
      "volume": 0.0
    },
    {
      "first": 22,
      "second": 24,
      "volume": 0.0
    },
    {
      "first": 22,
      "second": 25,
      "volume": 0.0
    },
    {
      "first": 22,
      "second": 26,
      "volume": 0.0
    },
    {
      "first": 22,
      "second": 27,
      "volume": 0.0
    },
    {
      "first": 22,
      "second": 28,
      "volume": 0.0
    },
    {
      "first": 22,
      "second": 29,
      "volume": 0.0
    },
    {
      "first": 22,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 22,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 23,
      "second": 24,
      "volume": 0.0
    },
    {
      "first": 23,
      "second": 25,
      "volume": 0.0
    },
    {
      "first": 23,
      "second": 26,
      "volume": 0.0
    },
    {
      "first": 23,
      "second": 27,
      "volume": 0.0
    },
    {
      "first": 23,
      "second": 28,
      "volume": 0.0
    },
    {
      "first": 23,
      "second": 29,
      "volume": 0.0
    },
    {
      "first": 23,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 23,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 24,
      "second": 25,
      "volume": 0.0
    },
    {
      "first": 24,
      "second": 26,
      "volume": 0.0
    },
    {
      "first": 24,
      "second": 27,
      "volume": 0.0
    },
    {
      "first": 24,
      "second": 28,
      "volume": 0.0
    },
    {
      "first": 24,
      "second": 29,
      "volume": 0.0
    },
    {
      "first": 24,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 24,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 25,
      "second": 26,
      "volume": 0.0
    },
    {
      "first": 25,
      "second": 27,
      "volume": 0.0
    },
    {
      "first": 25,
      "second": 28,
      "volume": 0.0
    },
    {
      "first": 25,
      "second": 29,
      "volume": 0.0
    },
    {
      "first": 25,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 25,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 26,
      "second": 27,
      "volume": 0.0
    },
    {
      "first": 26,
      "second": 28,
      "volume": 0.0
    },
    {
      "first": 26,
      "second": 29,
      "volume": 0.0
    },
    {
      "first": 26,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 26,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 27,
      "second": 28,
      "volume": 0.0
    },
    {
      "first": 27,
      "second": 29,
      "volume": 0.0
    },
    {
      "first": 27,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 27,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 28,
      "second": 29,
      "volume": 0.0
    },
    {
      "first": 28,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 28,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 29,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 29,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 30,
      "second": 31,
      "volume": 0.0
    }
  ]
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 656050.4498648547 / 656050.450 | PASS |
| travel_mm = 0 mm · [picture](solidcraft/edit-01.png) | 656050.4498648547 / 656050.450 | PASS |
| travel_mm = 40 mm · [picture](solidcraft/edit-02.png) | 656050.4498648547 / 656050.450 | PASS |
| travel_mm = 20 mm · [picture](solidcraft/edit-03.png) | 656050.4498648547 / 656050.450 | PASS |

All local probe coordinates and expected values are in result.json.

## mitcad: PASS

[Measurements and probes](mitcad/result.json) · [Commands](mitcad/commands.txt)

![mitcad](mitcad/picture.png)

```json
{
  "expected": {
    "volume": 656050.4498647081,
    "bounds": [
      [
        2.0,
        -110,
        -138
      ],
      [
        160,
        110,
        10
      ]
    ],
    "solids": 31,
    "error": null,
    "parts": [
      {
        "name": "Support L",
        "volume": 104208.89154204,
        "bounds": [
          [
            9.65966337,
            -71,
            -120
          ],
          [
            140,
            -59,
            3.1
          ]
        ]
      },
      {
        "name": "Housing L",
        "volume": 56332.3397076,
        "bounds": [
          [
            2.0,
            -77.3,
            -138
          ],
          [
            113.0,
            -55.699999999999996,
            -36
          ]
        ]
      },
      {
        "name": "Cover L",
        "volume": 48255.07645349,
        "bounds": [
          [
            2.0,
            -58.7,
            -138
          ],
          [
            113.0,
            -52.7,
            -36
          ]
        ]
      },
      {
        "name": "Support R",
        "volume": 104208.89154204,
        "bounds": [
          [
            9.65966337,
            59,
            -120
          ],
          [
            140,
            71,
            3.1
          ]
        ]
      },
      {
        "name": "Housing R",
        "volume": 56332.3397076,
        "bounds": [
          [
            2.0,
            52.7,
            -138
          ],
          [
            113.0,
            74.30000000000001,
            -36
          ]
        ]
      },
      {
        "name": "Cover R",
        "volume": 48255.07645349,
        "bounds": [
          [
            2.0,
            71.3,
            -138
          ],
          [
            113.0,
            77.3,
            -36
          ]
        ]
      },
      {
        "name": "Tray",
        "volume": 232926.61021791,
        "bounds": [
          [
            6,
            -110,
            0
          ],
          [
            160,
            110,
            10
          ]
        ]
      },
      {
        "name": "Bolt L1",
        "volume": 574.275439943321,
        "bounds": [
          [
            82.5,
            -82.6,
            -109.5
          ],
          [
            89.5,
            -43.599999999999994,
            -102.5
          ]
        ]
      },
      {
        "name": "Sleeve L1-1",
        "volume": 235.90690474703797,
        "bounds": [
          [
            82,
            -77.6,
            -110
          ],
          [
            90,
            -71.0,
            -102
          ]
        ]
      },
      {
        "name": "Sleeve L1-2",
        "volume": 235.90690474703797,
        "bounds": [
          [
            82,
            -59.0,
            -110
          ],
          [
            90,
            -52.400000000000006,
            -102
          ]
        ]
      },
      {
        "name": "Washer L1-1",
        "volume": 98.57532348801374,
        "bounds": [
          [
            80,
            -78.6,
            -112
          ],
          [
            92,
            -77.6,
            -100
          ]
        ]
      },
      {
        "name": "Washer L1-2",
        "volume": 98.57532348801374,
        "bounds": [
          [
            80,
            -52.4,
            -112
          ],
          [
            92,
            -51.4,
            -100
          ]
        ]
      },
      {
        "name": "Nut L1",
        "volume": 139.56616372109337,
        "bounds": [
          [
            81.95854811567261,
            -51.4,
            -109.5
          ],
          [
            90.04145188432739,
            -46.4,
            -102.5
          ]
        ]
      },
      {
        "name": "Bolt L2",
        "volume": 574.275439943321,
        "bounds": [
          [
            90.0,
            -82.6,
            -79.5
          ],
          [
            97.0,
            -43.599999999999994,
            -72.5
          ]
        ]
      },
      {
        "name": "Sleeve L2-1",
        "volume": 235.90690474703797,
        "bounds": [
          [
            89.5,
            -77.6,
            -80
          ],
          [
            97.5,
            -71.0,
            -72
          ]
        ]
      },
      {
        "name": "Sleeve L2-2",
        "volume": 235.90690474703797,
        "bounds": [
          [
            89.5,
            -59.0,
            -80
          ],
          [
            97.5,
            -52.400000000000006,
            -72
          ]
        ]
      },
      {
        "name": "Washer L2-1",
        "volume": 98.57532348801374,
        "bounds": [
          [
            87.5,
            -78.6,
            -82
          ],
          [
            99.5,
            -77.6,
            -70
          ]
        ]
      },
      {
        "name": "Washer L2-2",
        "volume": 98.57532348801374,
        "bounds": [
          [
            87.5,
            -52.4,
            -82
          ],
          [
            99.5,
            -51.4,
            -70
          ]
        ]
      },
      {
        "name": "Nut L2",
        "volume": 139.56616372109337,
        "bounds": [
          [
            89.45854811567261,
            -51.4,
            -79.5
          ],
          [
            97.54145188432739,
            -46.4,
            -72.5
          ]
        ]
      },
      {
        "name": "Bolt R1",
        "volume": 574.275439943321,
        "bounds": [
          [
            82.5,
            47.4,
            -109.5
          ],
          [
            89.5,
            86.4,
            -102.5
          ]
        ]
      },
      {
        "name": "Sleeve R1-1",
        "volume": 235.90690474703797,
        "bounds": [
          [
            82,
            52.400000000000006,
            -110
          ],
          [
            90,
            59.0,
            -102
          ]
        ]
      },
      {
        "name": "Sleeve R1-2",
        "volume": 235.90690474703797,
        "bounds": [
          [
            82,
            71.0,
            -110
          ],
          [
            90,
            77.6,
            -102
          ]
        ]
      },
      {
        "name": "Washer R1-1",
        "volume": 98.57532348801374,
        "bounds": [
          [
            80,
            51.4,
            -112
          ],
          [
            92,
            52.4,
            -100
          ]
        ]
      },
      {
        "name": "Washer R1-2",
        "volume": 98.57532348801374,
        "bounds": [
          [
            80,
            77.6,
            -112
          ],
          [
            92,
            78.6,
            -100
          ]
        ]
      },
      {
        "name": "Nut R1",
        "volume": 139.56616372109337,
        "bounds": [
          [
            81.95854811567261,
            78.6,
            -109.5
          ],
          [
            90.04145188432739,
            83.6,
            -102.5
          ]
        ]
      },
      {
        "name": "Bolt R2",
        "volume": 574.275439943321,
        "bounds": [
          [
            90.0,
            47.4,
            -79.5
          ],
          [
            97.0,
            86.4,
            -72.5
          ]
        ]
      },
      {
        "name": "Sleeve R2-1",
        "volume": 235.90690474703797,
        "bounds": [
          [
            89.5,
            52.400000000000006,
            -80
          ],
          [
            97.5,
            59.0,
            -72
          ]
        ]
      },
      {
        "name": "Sleeve R2-2",
        "volume": 235.90690474703797,
        "bounds": [
          [
            89.5,
            71.0,
            -80
          ],
          [
            97.5,
            77.6,
            -72
          ]
        ]
      },
      {
        "name": "Washer R2-1",
        "volume": 98.57532348801374,
        "bounds": [
          [
            87.5,
            51.4,
            -82
          ],
          [
            99.5,
            52.4,
            -70
          ]
        ]
      },
      {
        "name": "Washer R2-2",
        "volume": 98.57532348801374,
        "bounds": [
          [
            87.5,
            77.6,
            -82
          ],
          [
            99.5,
            78.6,
            -70
          ]
        ]
      },
      {
        "name": "Nut R2",
        "volume": 139.56616372109337,
        "bounds": [
          [
            89.45854811567261,
            78.6,
            -79.5
          ],
          [
            97.54145188432739,
            83.6,
            -72.5
          ]
        ]
      }
    ]
  },
  "measured": {
    "solids": 31,
    "parts": [
      {
        "volume": 104208.89154206023,
        "bounds": [
          [
            9.659663370269374,
            -71.0,
            -120.0
          ],
          [
            140.0,
            -59.0,
            3.1
          ]
        ]
      },
      {
        "volume": 104208.89154206023,
        "bounds": [
          [
            9.659663370269374,
            59.0,
            -120.0
          ],
          [
            140.0,
            71.0,
            3.1
          ]
        ]
      },
      {
        "volume": 56332.33970762914,
        "bounds": [
          [
            1.9999999999999996,
            -77.3,
            -138.0
          ],
          [
            113.0,
            -55.699999999999996,
            -35.999999999999986
          ]
        ]
      },
      {
        "volume": 56332.33970762914,
        "bounds": [
          [
            1.9999999999999996,
            52.7,
            -138.0
          ],
          [
            113.0,
            74.30000000000001,
            -35.999999999999986
          ]
        ]
      },
      {
        "volume": 48255.07645351153,
        "bounds": [
          [
            1.9999999999999996,
            -58.70000000000001,
            -138.0
          ],
          [
            113.0,
            -52.7,
            -35.999999999999986
          ]
        ]
      },
      {
        "volume": 48255.07645351153,
        "bounds": [
          [
            1.9999999999999996,
            71.3,
            -138.0
          ],
          [
            113.0,
            77.3,
            -35.999999999999986
          ]
        ]
      },
      {
        "volume": 232926.6102179147,
        "bounds": [
          [
            6.0,
            -110.0,
            -4.440892098500626e-16
          ],
          [
            160.0,
            110.0,
            10.0
          ]
        ]
      },
      {
        "volume": 574.275439943323,
        "bounds": [
          [
            82.5,
            -82.6,
            -109.5
          ],
          [
            89.5,
            -43.599999999999994,
            -102.5
          ]
        ]
      },
      {
        "volume": 235.90690474703786,
        "bounds": [
          [
            82.0,
            -77.6,
            -110.0
          ],
          [
            90.0,
            -71.0,
            -102.0
          ]
        ]
      },
      {
        "volume": 98.57532348801374,
        "bounds": [
          [
            80.0,
            -78.6,
            -112.0
          ],
          [
            92.0,
            -77.6,
            -100.0
          ]
        ]
      },
      {
        "volume": 139.56616372109093,
        "bounds": [
          [
            81.958548115673,
            -51.4,
            -109.5
          ],
          [
            90.041451884327,
            -46.4,
            -102.5
          ]
        ]
      },
      {
        "volume": 235.90690474703786,
        "bounds": [
          [
            82.0,
            -59.0,
            -110.0
          ],
          [
            90.0,
            -52.4,
            -102.0
          ]
        ]
      },
      {
        "volume": 98.57532348801374,
        "bounds": [
          [
            80.0,
            -52.4,
            -112.0
          ],
          [
            92.0,
            -51.4,
            -100.0
          ]
        ]
      },
      {
        "volume": 574.275439943323,
        "bounds": [
          [
            90.0,
            -82.6,
            -79.5
          ],
          [
            97.0,
            -43.599999999999994,
            -72.5
          ]
        ]
      },
      {
        "volume": 235.90690474703786,
        "bounds": [
          [
            89.5,
            -77.6,
            -80.0
          ],
          [
            97.5,
            -71.0,
            -72.0
          ]
        ]
      },
      {
        "volume": 235.90690474703786,
        "bounds": [
          [
            89.5,
            -59.0,
            -80.0
          ],
          [
            97.5,
            -52.4,
            -72.0
          ]
        ]
      },
      {
        "volume": 98.57532348801374,
        "bounds": [
          [
            87.5,
            -78.6,
            -82.0
          ],
          [
            99.5,
            -77.6,
            -70.0
          ]
        ]
      },
      {
        "volume": 98.57532348801374,
        "bounds": [
          [
            87.5,
            -52.4,
            -82.0
          ],
          [
            99.5,
            -51.4,
            -70.0
          ]
        ]
      },
      {
        "volume": 139.56616372109093,
        "bounds": [
          [
            89.458548115673,
            -51.4,
            -79.5
          ],
          [
            97.541451884327,
            -46.4,
            -72.5
          ]
        ]
      },
      {
        "volume": 574.275439943323,
        "bounds": [
          [
            82.5,
            47.4,
            -109.5
          ],
          [
            89.5,
            86.4,
            -102.5
          ]
        ]
      },
      {
        "volume": 235.90690474703786,
        "bounds": [
          [
            82.0,
            52.400000000000006,
            -110.0
          ],
          [
            90.0,
            59.00000000000001,
            -102.0
          ]
        ]
      },
      {
        "volume": 235.90690474703786,
        "bounds": [
          [
            82.0,
            71.0,
            -110.0
          ],
          [
            90.0,
            77.6,
            -102.0
          ]
        ]
      },
      {
        "volume": 98.57532348801374,
        "bounds": [
          [
            80.0,
            51.4,
            -112.0
          ],
          [
            92.0,
            52.4,
            -100.0
          ]
        ]
      },
      {
        "volume": 98.57532348801374,
        "bounds": [
          [
            80.0,
            77.6,
            -112.0
          ],
          [
            92.0,
            78.6,
            -100.0
          ]
        ]
      },
      {
        "volume": 139.56616372109093,
        "bounds": [
          [
            81.958548115673,
            78.6,
            -109.5
          ],
          [
            90.041451884327,
            83.6,
            -102.5
          ]
        ]
      },
      {
        "volume": 574.275439943323,
        "bounds": [
          [
            90.0,
            47.4,
            -79.5
          ],
          [
            97.0,
            86.4,
            -72.5
          ]
        ]
      },
      {
        "volume": 235.90690474703786,
        "bounds": [
          [
            89.5,
            52.400000000000006,
            -80.0
          ],
          [
            97.5,
            59.00000000000001,
            -72.0
          ]
        ]
      },
      {
        "volume": 235.90690474703786,
        "bounds": [
          [
            89.5,
            71.0,
            -80.0
          ],
          [
            97.5,
            77.6,
            -72.0
          ]
        ]
      },
      {
        "volume": 98.57532348801374,
        "bounds": [
          [
            87.5,
            51.4,
            -82.0
          ],
          [
            99.5,
            52.4,
            -70.0
          ]
        ]
      },
      {
        "volume": 98.57532348801374,
        "bounds": [
          [
            87.5,
            77.6,
            -82.0
          ],
          [
            99.5,
            78.6,
            -70.0
          ]
        ]
      },
      {
        "volume": 139.56616372109093,
        "bounds": [
          [
            89.458548115673,
            78.6,
            -79.5
          ],
          [
            97.541451884327,
            83.6,
            -72.5
          ]
        ]
      }
    ],
    "volume": 656050.4498648546,
    "bounds": [
      [
        1.9999999999999996,
        -110.0,
        -138.0
      ],
      [
        160.0,
        110.0,
        10.0
      ]
    ]
  },
  "step_volume": 656050.449864782,
  "step_fixed_volume": 656050.4498647831,
  "step_integration_error": 3.4313378957769596e-15,
  "problem": null,
  "assertions": []
}
```

### Individual assembly solids and interference

```json
{
  "expected": [
    {
      "name": "Support L",
      "volume": 104208.89154204,
      "bounds": [
        [
          9.65966337,
          -71,
          -120
        ],
        [
          140,
          -59,
          3.1
        ]
      ]
    },
    {
      "name": "Housing L",
      "volume": 56332.3397076,
      "bounds": [
        [
          2.0,
          -77.3,
          -138
        ],
        [
          113.0,
          -55.699999999999996,
          -36
        ]
      ]
    },
    {
      "name": "Cover L",
      "volume": 48255.07645349,
      "bounds": [
        [
          2.0,
          -58.7,
          -138
        ],
        [
          113.0,
          -52.7,
          -36
        ]
      ]
    },
    {
      "name": "Support R",
      "volume": 104208.89154204,
      "bounds": [
        [
          9.65966337,
          59,
          -120
        ],
        [
          140,
          71,
          3.1
        ]
      ]
    },
    {
      "name": "Housing R",
      "volume": 56332.3397076,
      "bounds": [
        [
          2.0,
          52.7,
          -138
        ],
        [
          113.0,
          74.30000000000001,
          -36
        ]
      ]
    },
    {
      "name": "Cover R",
      "volume": 48255.07645349,
      "bounds": [
        [
          2.0,
          71.3,
          -138
        ],
        [
          113.0,
          77.3,
          -36
        ]
      ]
    },
    {
      "name": "Tray",
      "volume": 232926.61021791,
      "bounds": [
        [
          6,
          -110,
          0
        ],
        [
          160,
          110,
          10
        ]
      ]
    },
    {
      "name": "Bolt L1",
      "volume": 574.275439943321,
      "bounds": [
        [
          82.5,
          -82.6,
          -109.5
        ],
        [
          89.5,
          -43.599999999999994,
          -102.5
        ]
      ]
    },
    {
      "name": "Sleeve L1-1",
      "volume": 235.90690474703797,
      "bounds": [
        [
          82,
          -77.6,
          -110
        ],
        [
          90,
          -71.0,
          -102
        ]
      ]
    },
    {
      "name": "Sleeve L1-2",
      "volume": 235.90690474703797,
      "bounds": [
        [
          82,
          -59.0,
          -110
        ],
        [
          90,
          -52.400000000000006,
          -102
        ]
      ]
    },
    {
      "name": "Washer L1-1",
      "volume": 98.57532348801374,
      "bounds": [
        [
          80,
          -78.6,
          -112
        ],
        [
          92,
          -77.6,
          -100
        ]
      ]
    },
    {
      "name": "Washer L1-2",
      "volume": 98.57532348801374,
      "bounds": [
        [
          80,
          -52.4,
          -112
        ],
        [
          92,
          -51.4,
          -100
        ]
      ]
    },
    {
      "name": "Nut L1",
      "volume": 139.56616372109337,
      "bounds": [
        [
          81.95854811567261,
          -51.4,
          -109.5
        ],
        [
          90.04145188432739,
          -46.4,
          -102.5
        ]
      ]
    },
    {
      "name": "Bolt L2",
      "volume": 574.275439943321,
      "bounds": [
        [
          90.0,
          -82.6,
          -79.5
        ],
        [
          97.0,
          -43.599999999999994,
          -72.5
        ]
      ]
    },
    {
      "name": "Sleeve L2-1",
      "volume": 235.90690474703797,
      "bounds": [
        [
          89.5,
          -77.6,
          -80
        ],
        [
          97.5,
          -71.0,
          -72
        ]
      ]
    },
    {
      "name": "Sleeve L2-2",
      "volume": 235.90690474703797,
      "bounds": [
        [
          89.5,
          -59.0,
          -80
        ],
        [
          97.5,
          -52.400000000000006,
          -72
        ]
      ]
    },
    {
      "name": "Washer L2-1",
      "volume": 98.57532348801374,
      "bounds": [
        [
          87.5,
          -78.6,
          -82
        ],
        [
          99.5,
          -77.6,
          -70
        ]
      ]
    },
    {
      "name": "Washer L2-2",
      "volume": 98.57532348801374,
      "bounds": [
        [
          87.5,
          -52.4,
          -82
        ],
        [
          99.5,
          -51.4,
          -70
        ]
      ]
    },
    {
      "name": "Nut L2",
      "volume": 139.56616372109337,
      "bounds": [
        [
          89.45854811567261,
          -51.4,
          -79.5
        ],
        [
          97.54145188432739,
          -46.4,
          -72.5
        ]
      ]
    },
    {
      "name": "Bolt R1",
      "volume": 574.275439943321,
      "bounds": [
        [
          82.5,
          47.4,
          -109.5
        ],
        [
          89.5,
          86.4,
          -102.5
        ]
      ]
    },
    {
      "name": "Sleeve R1-1",
      "volume": 235.90690474703797,
      "bounds": [
        [
          82,
          52.400000000000006,
          -110
        ],
        [
          90,
          59.0,
          -102
        ]
      ]
    },
    {
      "name": "Sleeve R1-2",
      "volume": 235.90690474703797,
      "bounds": [
        [
          82,
          71.0,
          -110
        ],
        [
          90,
          77.6,
          -102
        ]
      ]
    },
    {
      "name": "Washer R1-1",
      "volume": 98.57532348801374,
      "bounds": [
        [
          80,
          51.4,
          -112
        ],
        [
          92,
          52.4,
          -100
        ]
      ]
    },
    {
      "name": "Washer R1-2",
      "volume": 98.57532348801374,
      "bounds": [
        [
          80,
          77.6,
          -112
        ],
        [
          92,
          78.6,
          -100
        ]
      ]
    },
    {
      "name": "Nut R1",
      "volume": 139.56616372109337,
      "bounds": [
        [
          81.95854811567261,
          78.6,
          -109.5
        ],
        [
          90.04145188432739,
          83.6,
          -102.5
        ]
      ]
    },
    {
      "name": "Bolt R2",
      "volume": 574.275439943321,
      "bounds": [
        [
          90.0,
          47.4,
          -79.5
        ],
        [
          97.0,
          86.4,
          -72.5
        ]
      ]
    },
    {
      "name": "Sleeve R2-1",
      "volume": 235.90690474703797,
      "bounds": [
        [
          89.5,
          52.400000000000006,
          -80
        ],
        [
          97.5,
          59.0,
          -72
        ]
      ]
    },
    {
      "name": "Sleeve R2-2",
      "volume": 235.90690474703797,
      "bounds": [
        [
          89.5,
          71.0,
          -80
        ],
        [
          97.5,
          77.6,
          -72
        ]
      ]
    },
    {
      "name": "Washer R2-1",
      "volume": 98.57532348801374,
      "bounds": [
        [
          87.5,
          51.4,
          -82
        ],
        [
          99.5,
          52.4,
          -70
        ]
      ]
    },
    {
      "name": "Washer R2-2",
      "volume": 98.57532348801374,
      "bounds": [
        [
          87.5,
          77.6,
          -82
        ],
        [
          99.5,
          78.6,
          -70
        ]
      ]
    },
    {
      "name": "Nut R2",
      "volume": 139.56616372109337,
      "bounds": [
        [
          89.45854811567261,
          78.6,
          -79.5
        ],
        [
          97.54145188432739,
          83.6,
          -72.5
        ]
      ]
    }
  ],
  "native": [
    {
      "volume": 104208.89154206023,
      "bounds": [
        [
          9.659663370269374,
          -71.0,
          -120.0
        ],
        [
          140.0,
          -59.0,
          3.1
        ]
      ]
    },
    {
      "volume": 104208.89154206023,
      "bounds": [
        [
          9.659663370269374,
          59.0,
          -120.0
        ],
        [
          140.0,
          71.0,
          3.1
        ]
      ]
    },
    {
      "volume": 56332.33970762914,
      "bounds": [
        [
          1.9999999999999996,
          -77.3,
          -138.0
        ],
        [
          113.0,
          -55.699999999999996,
          -35.999999999999986
        ]
      ]
    },
    {
      "volume": 56332.33970762914,
      "bounds": [
        [
          1.9999999999999996,
          52.7,
          -138.0
        ],
        [
          113.0,
          74.30000000000001,
          -35.999999999999986
        ]
      ]
    },
    {
      "volume": 48255.07645351153,
      "bounds": [
        [
          1.9999999999999996,
          -58.70000000000001,
          -138.0
        ],
        [
          113.0,
          -52.7,
          -35.999999999999986
        ]
      ]
    },
    {
      "volume": 48255.07645351153,
      "bounds": [
        [
          1.9999999999999996,
          71.3,
          -138.0
        ],
        [
          113.0,
          77.3,
          -35.999999999999986
        ]
      ]
    },
    {
      "volume": 232926.6102179147,
      "bounds": [
        [
          6.0,
          -110.0,
          -4.440892098500626e-16
        ],
        [
          160.0,
          110.0,
          10.0
        ]
      ]
    },
    {
      "volume": 574.275439943323,
      "bounds": [
        [
          82.5,
          -82.6,
          -109.5
        ],
        [
          89.5,
          -43.599999999999994,
          -102.5
        ]
      ]
    },
    {
      "volume": 235.90690474703786,
      "bounds": [
        [
          82.0,
          -77.6,
          -110.0
        ],
        [
          90.0,
          -71.0,
          -102.0
        ]
      ]
    },
    {
      "volume": 98.57532348801374,
      "bounds": [
        [
          80.0,
          -78.6,
          -112.0
        ],
        [
          92.0,
          -77.6,
          -100.0
        ]
      ]
    },
    {
      "volume": 139.56616372109093,
      "bounds": [
        [
          81.958548115673,
          -51.4,
          -109.5
        ],
        [
          90.041451884327,
          -46.4,
          -102.5
        ]
      ]
    },
    {
      "volume": 235.90690474703786,
      "bounds": [
        [
          82.0,
          -59.0,
          -110.0
        ],
        [
          90.0,
          -52.4,
          -102.0
        ]
      ]
    },
    {
      "volume": 98.57532348801374,
      "bounds": [
        [
          80.0,
          -52.4,
          -112.0
        ],
        [
          92.0,
          -51.4,
          -100.0
        ]
      ]
    },
    {
      "volume": 574.275439943323,
      "bounds": [
        [
          90.0,
          -82.6,
          -79.5
        ],
        [
          97.0,
          -43.599999999999994,
          -72.5
        ]
      ]
    },
    {
      "volume": 235.90690474703786,
      "bounds": [
        [
          89.5,
          -77.6,
          -80.0
        ],
        [
          97.5,
          -71.0,
          -72.0
        ]
      ]
    },
    {
      "volume": 235.90690474703786,
      "bounds": [
        [
          89.5,
          -59.0,
          -80.0
        ],
        [
          97.5,
          -52.4,
          -72.0
        ]
      ]
    },
    {
      "volume": 98.57532348801374,
      "bounds": [
        [
          87.5,
          -78.6,
          -82.0
        ],
        [
          99.5,
          -77.6,
          -70.0
        ]
      ]
    },
    {
      "volume": 98.57532348801374,
      "bounds": [
        [
          87.5,
          -52.4,
          -82.0
        ],
        [
          99.5,
          -51.4,
          -70.0
        ]
      ]
    },
    {
      "volume": 139.56616372109093,
      "bounds": [
        [
          89.458548115673,
          -51.4,
          -79.5
        ],
        [
          97.541451884327,
          -46.4,
          -72.5
        ]
      ]
    },
    {
      "volume": 574.275439943323,
      "bounds": [
        [
          82.5,
          47.4,
          -109.5
        ],
        [
          89.5,
          86.4,
          -102.5
        ]
      ]
    },
    {
      "volume": 235.90690474703786,
      "bounds": [
        [
          82.0,
          52.400000000000006,
          -110.0
        ],
        [
          90.0,
          59.00000000000001,
          -102.0
        ]
      ]
    },
    {
      "volume": 235.90690474703786,
      "bounds": [
        [
          82.0,
          71.0,
          -110.0
        ],
        [
          90.0,
          77.6,
          -102.0
        ]
      ]
    },
    {
      "volume": 98.57532348801374,
      "bounds": [
        [
          80.0,
          51.4,
          -112.0
        ],
        [
          92.0,
          52.4,
          -100.0
        ]
      ]
    },
    {
      "volume": 98.57532348801374,
      "bounds": [
        [
          80.0,
          77.6,
          -112.0
        ],
        [
          92.0,
          78.6,
          -100.0
        ]
      ]
    },
    {
      "volume": 139.56616372109093,
      "bounds": [
        [
          81.958548115673,
          78.6,
          -109.5
        ],
        [
          90.041451884327,
          83.6,
          -102.5
        ]
      ]
    },
    {
      "volume": 574.275439943323,
      "bounds": [
        [
          90.0,
          47.4,
          -79.5
        ],
        [
          97.0,
          86.4,
          -72.5
        ]
      ]
    },
    {
      "volume": 235.90690474703786,
      "bounds": [
        [
          89.5,
          52.400000000000006,
          -80.0
        ],
        [
          97.5,
          59.00000000000001,
          -72.0
        ]
      ]
    },
    {
      "volume": 235.90690474703786,
      "bounds": [
        [
          89.5,
          71.0,
          -80.0
        ],
        [
          97.5,
          77.6,
          -72.0
        ]
      ]
    },
    {
      "volume": 98.57532348801374,
      "bounds": [
        [
          87.5,
          51.4,
          -82.0
        ],
        [
          99.5,
          52.4,
          -70.0
        ]
      ]
    },
    {
      "volume": 98.57532348801374,
      "bounds": [
        [
          87.5,
          77.6,
          -82.0
        ],
        [
          99.5,
          78.6,
          -70.0
        ]
      ]
    },
    {
      "volume": 139.56616372109093,
      "bounds": [
        [
          89.458548115673,
          78.6,
          -79.5
        ],
        [
          97.541451884327,
          83.6,
          -72.5
        ]
      ]
    }
  ],
  "step": [
    {
      "volume": 104208.89154203933,
      "bounds": [
        [
          9.659663370269,
          -71.0,
          -120.0
        ],
        [
          140.0,
          -59.0,
          3.1
        ]
      ]
    },
    {
      "volume": 104208.89154203933,
      "bounds": [
        [
          9.659663370269,
          59.0,
          -120.0
        ],
        [
          140.0,
          71.0,
          3.1
        ]
      ]
    },
    {
      "volume": 56332.3397076214,
      "bounds": [
        [
          1.9999999999999996,
          -77.3,
          -138.0
        ],
        [
          113.0,
          -55.699999999999996,
          -35.99999999999977
        ]
      ]
    },
    {
      "volume": 56332.33970762143,
      "bounds": [
        [
          1.9999999999999996,
          52.7,
          -138.0
        ],
        [
          113.0,
          74.30000000000001,
          -35.99999999999977
        ]
      ]
    },
    {
      "volume": 48255.07645350406,
      "bounds": [
        [
          1.9999999999999996,
          -58.70000000000071,
          -138.0
        ],
        [
          113.0,
          -52.7,
          -35.99999999999977
        ]
      ]
    },
    {
      "volume": 48255.07645350403,
      "bounds": [
        [
          1.9999999999999996,
          71.29999999999929,
          -138.0
        ],
        [
          113.0,
          77.3,
          -35.99999999999977
        ]
      ]
    },
    {
      "volume": 232926.61021791474,
      "bounds": [
        [
          6.0,
          -110.0,
          -1.4210854715202004e-14
        ],
        [
          160.0,
          110.0,
          10.0
        ]
      ]
    },
    {
      "volume": 574.2754399433232,
      "bounds": [
        [
          82.5,
          -82.6,
          -109.5
        ],
        [
          89.5,
          -43.599999999999994,
          -102.5
        ]
      ]
    },
    {
      "volume": 235.90690474703786,
      "bounds": [
        [
          82.0,
          -77.6,
          -110.0
        ],
        [
          90.0,
          -71.0,
          -102.0
        ]
      ]
    },
    {
      "volume": 98.57532348801374,
      "bounds": [
        [
          80.0,
          -78.6,
          -112.0
        ],
        [
          92.0,
          -77.6,
          -100.0
        ]
      ]
    },
    {
      "volume": 139.56616372109644,
      "bounds": [
        [
          81.958548115673,
          -51.4,
          -109.50000000000027
        ],
        [
          90.041451884327,
          -46.4,
          -102.49999999999973
        ]
      ]
    },
    {
      "volume": 235.90690474703786,
      "bounds": [
        [
          82.0,
          -59.0,
          -110.0
        ],
        [
          90.0,
          -52.4,
          -102.0
        ]
      ]
    },
    {
      "volume": 98.57532348801374,
      "bounds": [
        [
          80.0,
          -52.4,
          -112.0
        ],
        [
          92.0,
          -51.4,
          -100.0
        ]
      ]
    },
    {
      "volume": 574.2754399433232,
      "bounds": [
        [
          90.0,
          -82.6,
          -79.5
        ],
        [
          97.0,
          -43.599999999999994,
          -72.5
        ]
      ]
    },
    {
      "volume": 235.90690474703783,
      "bounds": [
        [
          89.5,
          -77.6,
          -80.0
        ],
        [
          97.5,
          -71.0,
          -72.0
        ]
      ]
    },
    {
      "volume": 235.90690474703783,
      "bounds": [
        [
          89.5,
          -59.0,
          -80.0
        ],
        [
          97.5,
          -52.4,
          -72.0
        ]
      ]
    },
    {
      "volume": 98.57532348801371,
      "bounds": [
        [
          87.5,
          -78.6,
          -82.0
        ],
        [
          99.5,
          -77.6,
          -70.0
        ]
      ]
    },
    {
      "volume": 98.57532348801371,
      "bounds": [
        [
          87.5,
          -52.4,
          -82.0
        ],
        [
          99.5,
          -51.4,
          -70.0
        ]
      ]
    },
    {
      "volume": 139.56616372109644,
      "bounds": [
        [
          89.458548115673,
          -51.4,
          -79.50000000000027
        ],
        [
          97.541451884327,
          -46.4,
          -72.49999999999973
        ]
      ]
    },
    {
      "volume": 574.2754399433232,
      "bounds": [
        [
          82.5,
          47.4,
          -109.5
        ],
        [
          89.5,
          86.4,
          -102.5
        ]
      ]
    },
    {
      "volume": 235.90690474703786,
      "bounds": [
        [
          82.0,
          52.400000000000006,
          -110.0
        ],
        [
          90.0,
          59.00000000000001,
          -102.0
        ]
      ]
    },
    {
      "volume": 235.90690474703786,
      "bounds": [
        [
          82.0,
          71.0,
          -110.0
        ],
        [
          90.0,
          77.6,
          -102.0
        ]
      ]
    },
    {
      "volume": 98.57532348801374,
      "bounds": [
        [
          80.0,
          51.4,
          -112.0
        ],
        [
          92.0,
          52.4,
          -100.0
        ]
      ]
    },
    {
      "volume": 98.57532348801374,
      "bounds": [
        [
          80.0,
          77.6,
          -112.0
        ],
        [
          92.0,
          78.6,
          -100.0
        ]
      ]
    },
    {
      "volume": 139.56616372109644,
      "bounds": [
        [
          81.958548115673,
          78.6,
          -109.50000000000027
        ],
        [
          90.041451884327,
          83.6,
          -102.49999999999973
        ]
      ]
    },
    {
      "volume": 574.2754399433232,
      "bounds": [
        [
          90.0,
          47.4,
          -79.5
        ],
        [
          97.0,
          86.4,
          -72.5
        ]
      ]
    },
    {
      "volume": 235.90690474703783,
      "bounds": [
        [
          89.5,
          52.400000000000006,
          -80.0
        ],
        [
          97.5,
          59.00000000000001,
          -72.0
        ]
      ]
    },
    {
      "volume": 235.90690474703783,
      "bounds": [
        [
          89.5,
          71.0,
          -80.0
        ],
        [
          97.5,
          77.6,
          -72.0
        ]
      ]
    },
    {
      "volume": 98.57532348801371,
      "bounds": [
        [
          87.5,
          51.4,
          -82.0
        ],
        [
          99.5,
          52.4,
          -70.0
        ]
      ]
    },
    {
      "volume": 98.57532348801371,
      "bounds": [
        [
          87.5,
          77.6,
          -82.0
        ],
        [
          99.5,
          78.6,
          -70.0
        ]
      ]
    },
    {
      "volume": 139.56616372109644,
      "bounds": [
        [
          89.458548115673,
          78.6,
          -79.50000000000027
        ],
        [
          97.541451884327,
          83.6,
          -72.49999999999973
        ]
      ]
    }
  ],
  "overlaps": [
    {
      "first": 1,
      "second": 2,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 3,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 4,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 5,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 6,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 7,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 8,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 9,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 10,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 11,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 12,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 13,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 14,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 15,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 16,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 17,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 18,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 19,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 20,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 21,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 22,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 23,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 24,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 25,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 26,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 27,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 28,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 29,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 1,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 3,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 4,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 5,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 6,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 7,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 8,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 9,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 10,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 11,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 12,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 13,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 14,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 15,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 16,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 17,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 18,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 19,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 20,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 21,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 22,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 23,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 24,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 25,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 26,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 27,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 28,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 29,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 2,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 4,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 5,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 6,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 7,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 8,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 9,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 10,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 11,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 12,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 13,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 14,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 15,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 16,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 17,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 18,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 19,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 20,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 21,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 22,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 23,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 24,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 25,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 26,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 27,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 28,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 29,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 3,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 5,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 6,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 7,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 8,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 9,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 10,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 11,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 12,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 13,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 14,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 15,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 16,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 17,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 18,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 19,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 20,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 21,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 22,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 23,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 24,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 25,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 26,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 27,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 28,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 29,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 4,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 5,
      "second": 6,
      "volume": 0.0
    },
    {
      "first": 5,
      "second": 7,
      "volume": 0.0
    },
    {
      "first": 5,
      "second": 8,
      "volume": 0.0
    },
    {
      "first": 5,
      "second": 9,
      "volume": 0.0
    },
    {
      "first": 5,
      "second": 10,
      "volume": 0.0
    },
    {
      "first": 5,
      "second": 11,
      "volume": 0.0
    },
    {
      "first": 5,
      "second": 12,
      "volume": 0.0
    },
    {
      "first": 5,
      "second": 13,
      "volume": 0.0
    },
    {
      "first": 5,
      "second": 14,
      "volume": 0.0
    },
    {
      "first": 5,
      "second": 15,
      "volume": 0.0
    },
    {
      "first": 5,
      "second": 16,
      "volume": 0.0
    },
    {
      "first": 5,
      "second": 17,
      "volume": 0.0
    },
    {
      "first": 5,
      "second": 18,
      "volume": 0.0
    },
    {
      "first": 5,
      "second": 19,
      "volume": 0.0
    },
    {
      "first": 5,
      "second": 20,
      "volume": 0.0
    },
    {
      "first": 5,
      "second": 21,
      "volume": 0.0
    },
    {
      "first": 5,
      "second": 22,
      "volume": 0.0
    },
    {
      "first": 5,
      "second": 23,
      "volume": 0.0
    },
    {
      "first": 5,
      "second": 24,
      "volume": 0.0
    },
    {
      "first": 5,
      "second": 25,
      "volume": 0.0
    },
    {
      "first": 5,
      "second": 26,
      "volume": 0.0
    },
    {
      "first": 5,
      "second": 27,
      "volume": 0.0
    },
    {
      "first": 5,
      "second": 28,
      "volume": 0.0
    },
    {
      "first": 5,
      "second": 29,
      "volume": 0.0
    },
    {
      "first": 5,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 5,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 6,
      "second": 7,
      "volume": 0.0
    },
    {
      "first": 6,
      "second": 8,
      "volume": 0.0
    },
    {
      "first": 6,
      "second": 9,
      "volume": 0.0
    },
    {
      "first": 6,
      "second": 10,
      "volume": 0.0
    },
    {
      "first": 6,
      "second": 11,
      "volume": 0.0
    },
    {
      "first": 6,
      "second": 12,
      "volume": 0.0
    },
    {
      "first": 6,
      "second": 13,
      "volume": 0.0
    },
    {
      "first": 6,
      "second": 14,
      "volume": 0.0
    },
    {
      "first": 6,
      "second": 15,
      "volume": 0.0
    },
    {
      "first": 6,
      "second": 16,
      "volume": 0.0
    },
    {
      "first": 6,
      "second": 17,
      "volume": 0.0
    },
    {
      "first": 6,
      "second": 18,
      "volume": 0.0
    },
    {
      "first": 6,
      "second": 19,
      "volume": 0.0
    },
    {
      "first": 6,
      "second": 20,
      "volume": 0.0
    },
    {
      "first": 6,
      "second": 21,
      "volume": 0.0
    },
    {
      "first": 6,
      "second": 22,
      "volume": 0.0
    },
    {
      "first": 6,
      "second": 23,
      "volume": 0.0
    },
    {
      "first": 6,
      "second": 24,
      "volume": 0.0
    },
    {
      "first": 6,
      "second": 25,
      "volume": 0.0
    },
    {
      "first": 6,
      "second": 26,
      "volume": 0.0
    },
    {
      "first": 6,
      "second": 27,
      "volume": 0.0
    },
    {
      "first": 6,
      "second": 28,
      "volume": 0.0
    },
    {
      "first": 6,
      "second": 29,
      "volume": 0.0
    },
    {
      "first": 6,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 6,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 7,
      "second": 8,
      "volume": 0.0
    },
    {
      "first": 7,
      "second": 9,
      "volume": 0.0
    },
    {
      "first": 7,
      "second": 10,
      "volume": 0.0
    },
    {
      "first": 7,
      "second": 11,
      "volume": 0.0
    },
    {
      "first": 7,
      "second": 12,
      "volume": 0.0
    },
    {
      "first": 7,
      "second": 13,
      "volume": 0.0
    },
    {
      "first": 7,
      "second": 14,
      "volume": 0.0
    },
    {
      "first": 7,
      "second": 15,
      "volume": 0.0
    },
    {
      "first": 7,
      "second": 16,
      "volume": 0.0
    },
    {
      "first": 7,
      "second": 17,
      "volume": 0.0
    },
    {
      "first": 7,
      "second": 18,
      "volume": 0.0
    },
    {
      "first": 7,
      "second": 19,
      "volume": 0.0
    },
    {
      "first": 7,
      "second": 20,
      "volume": 0.0
    },
    {
      "first": 7,
      "second": 21,
      "volume": 0.0
    },
    {
      "first": 7,
      "second": 22,
      "volume": 0.0
    },
    {
      "first": 7,
      "second": 23,
      "volume": 0.0
    },
    {
      "first": 7,
      "second": 24,
      "volume": 0.0
    },
    {
      "first": 7,
      "second": 25,
      "volume": 0.0
    },
    {
      "first": 7,
      "second": 26,
      "volume": 0.0
    },
    {
      "first": 7,
      "second": 27,
      "volume": 0.0
    },
    {
      "first": 7,
      "second": 28,
      "volume": 0.0
    },
    {
      "first": 7,
      "second": 29,
      "volume": 0.0
    },
    {
      "first": 7,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 7,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 8,
      "second": 9,
      "volume": 0.0
    },
    {
      "first": 8,
      "second": 10,
      "volume": 0.0
    },
    {
      "first": 8,
      "second": 11,
      "volume": 0.0
    },
    {
      "first": 8,
      "second": 12,
      "volume": 0.0
    },
    {
      "first": 8,
      "second": 13,
      "volume": 0.0
    },
    {
      "first": 8,
      "second": 14,
      "volume": 0.0
    },
    {
      "first": 8,
      "second": 15,
      "volume": 0.0
    },
    {
      "first": 8,
      "second": 16,
      "volume": 0.0
    },
    {
      "first": 8,
      "second": 17,
      "volume": 0.0
    },
    {
      "first": 8,
      "second": 18,
      "volume": 0.0
    },
    {
      "first": 8,
      "second": 19,
      "volume": 0.0
    },
    {
      "first": 8,
      "second": 20,
      "volume": 0.0
    },
    {
      "first": 8,
      "second": 21,
      "volume": 0.0
    },
    {
      "first": 8,
      "second": 22,
      "volume": 0.0
    },
    {
      "first": 8,
      "second": 23,
      "volume": 0.0
    },
    {
      "first": 8,
      "second": 24,
      "volume": 0.0
    },
    {
      "first": 8,
      "second": 25,
      "volume": 0.0
    },
    {
      "first": 8,
      "second": 26,
      "volume": 0.0
    },
    {
      "first": 8,
      "second": 27,
      "volume": 0.0
    },
    {
      "first": 8,
      "second": 28,
      "volume": 0.0
    },
    {
      "first": 8,
      "second": 29,
      "volume": 0.0
    },
    {
      "first": 8,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 8,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 9,
      "second": 10,
      "volume": 0.0
    },
    {
      "first": 9,
      "second": 11,
      "volume": 0.0
    },
    {
      "first": 9,
      "second": 12,
      "volume": 0.0
    },
    {
      "first": 9,
      "second": 13,
      "volume": 0.0
    },
    {
      "first": 9,
      "second": 14,
      "volume": 0.0
    },
    {
      "first": 9,
      "second": 15,
      "volume": 0.0
    },
    {
      "first": 9,
      "second": 16,
      "volume": 0.0
    },
    {
      "first": 9,
      "second": 17,
      "volume": 0.0
    },
    {
      "first": 9,
      "second": 18,
      "volume": 0.0
    },
    {
      "first": 9,
      "second": 19,
      "volume": 0.0
    },
    {
      "first": 9,
      "second": 20,
      "volume": 0.0
    },
    {
      "first": 9,
      "second": 21,
      "volume": 0.0
    },
    {
      "first": 9,
      "second": 22,
      "volume": 0.0
    },
    {
      "first": 9,
      "second": 23,
      "volume": 0.0
    },
    {
      "first": 9,
      "second": 24,
      "volume": 0.0
    },
    {
      "first": 9,
      "second": 25,
      "volume": 0.0
    },
    {
      "first": 9,
      "second": 26,
      "volume": 0.0
    },
    {
      "first": 9,
      "second": 27,
      "volume": 0.0
    },
    {
      "first": 9,
      "second": 28,
      "volume": 0.0
    },
    {
      "first": 9,
      "second": 29,
      "volume": 0.0
    },
    {
      "first": 9,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 9,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 10,
      "second": 11,
      "volume": 0.0
    },
    {
      "first": 10,
      "second": 12,
      "volume": 0.0
    },
    {
      "first": 10,
      "second": 13,
      "volume": 0.0
    },
    {
      "first": 10,
      "second": 14,
      "volume": 0.0
    },
    {
      "first": 10,
      "second": 15,
      "volume": 0.0
    },
    {
      "first": 10,
      "second": 16,
      "volume": 0.0
    },
    {
      "first": 10,
      "second": 17,
      "volume": 0.0
    },
    {
      "first": 10,
      "second": 18,
      "volume": 0.0
    },
    {
      "first": 10,
      "second": 19,
      "volume": 0.0
    },
    {
      "first": 10,
      "second": 20,
      "volume": 0.0
    },
    {
      "first": 10,
      "second": 21,
      "volume": 0.0
    },
    {
      "first": 10,
      "second": 22,
      "volume": 0.0
    },
    {
      "first": 10,
      "second": 23,
      "volume": 0.0
    },
    {
      "first": 10,
      "second": 24,
      "volume": 0.0
    },
    {
      "first": 10,
      "second": 25,
      "volume": 0.0
    },
    {
      "first": 10,
      "second": 26,
      "volume": 0.0
    },
    {
      "first": 10,
      "second": 27,
      "volume": 0.0
    },
    {
      "first": 10,
      "second": 28,
      "volume": 0.0
    },
    {
      "first": 10,
      "second": 29,
      "volume": 0.0
    },
    {
      "first": 10,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 10,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 11,
      "second": 12,
      "volume": 0.0
    },
    {
      "first": 11,
      "second": 13,
      "volume": 0.0
    },
    {
      "first": 11,
      "second": 14,
      "volume": 0.0
    },
    {
      "first": 11,
      "second": 15,
      "volume": 0.0
    },
    {
      "first": 11,
      "second": 16,
      "volume": 0.0
    },
    {
      "first": 11,
      "second": 17,
      "volume": 0.0
    },
    {
      "first": 11,
      "second": 18,
      "volume": 0.0
    },
    {
      "first": 11,
      "second": 19,
      "volume": 0.0
    },
    {
      "first": 11,
      "second": 20,
      "volume": 0.0
    },
    {
      "first": 11,
      "second": 21,
      "volume": 0.0
    },
    {
      "first": 11,
      "second": 22,
      "volume": 0.0
    },
    {
      "first": 11,
      "second": 23,
      "volume": 0.0
    },
    {
      "first": 11,
      "second": 24,
      "volume": 0.0
    },
    {
      "first": 11,
      "second": 25,
      "volume": 0.0
    },
    {
      "first": 11,
      "second": 26,
      "volume": 0.0
    },
    {
      "first": 11,
      "second": 27,
      "volume": 0.0
    },
    {
      "first": 11,
      "second": 28,
      "volume": 0.0
    },
    {
      "first": 11,
      "second": 29,
      "volume": 0.0
    },
    {
      "first": 11,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 11,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 12,
      "second": 13,
      "volume": 0.0
    },
    {
      "first": 12,
      "second": 14,
      "volume": 0.0
    },
    {
      "first": 12,
      "second": 15,
      "volume": 0.0
    },
    {
      "first": 12,
      "second": 16,
      "volume": 0.0
    },
    {
      "first": 12,
      "second": 17,
      "volume": 0.0
    },
    {
      "first": 12,
      "second": 18,
      "volume": 0.0
    },
    {
      "first": 12,
      "second": 19,
      "volume": 0.0
    },
    {
      "first": 12,
      "second": 20,
      "volume": 0.0
    },
    {
      "first": 12,
      "second": 21,
      "volume": 0.0
    },
    {
      "first": 12,
      "second": 22,
      "volume": 0.0
    },
    {
      "first": 12,
      "second": 23,
      "volume": 0.0
    },
    {
      "first": 12,
      "second": 24,
      "volume": 0.0
    },
    {
      "first": 12,
      "second": 25,
      "volume": 0.0
    },
    {
      "first": 12,
      "second": 26,
      "volume": 0.0
    },
    {
      "first": 12,
      "second": 27,
      "volume": 0.0
    },
    {
      "first": 12,
      "second": 28,
      "volume": 0.0
    },
    {
      "first": 12,
      "second": 29,
      "volume": 0.0
    },
    {
      "first": 12,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 12,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 13,
      "second": 14,
      "volume": 0.0
    },
    {
      "first": 13,
      "second": 15,
      "volume": 0.0
    },
    {
      "first": 13,
      "second": 16,
      "volume": 0.0
    },
    {
      "first": 13,
      "second": 17,
      "volume": 0.0
    },
    {
      "first": 13,
      "second": 18,
      "volume": 0.0
    },
    {
      "first": 13,
      "second": 19,
      "volume": 0.0
    },
    {
      "first": 13,
      "second": 20,
      "volume": 0.0
    },
    {
      "first": 13,
      "second": 21,
      "volume": 0.0
    },
    {
      "first": 13,
      "second": 22,
      "volume": 0.0
    },
    {
      "first": 13,
      "second": 23,
      "volume": 0.0
    },
    {
      "first": 13,
      "second": 24,
      "volume": 0.0
    },
    {
      "first": 13,
      "second": 25,
      "volume": 0.0
    },
    {
      "first": 13,
      "second": 26,
      "volume": 0.0
    },
    {
      "first": 13,
      "second": 27,
      "volume": 0.0
    },
    {
      "first": 13,
      "second": 28,
      "volume": 0.0
    },
    {
      "first": 13,
      "second": 29,
      "volume": 0.0
    },
    {
      "first": 13,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 13,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 14,
      "second": 15,
      "volume": 0.0
    },
    {
      "first": 14,
      "second": 16,
      "volume": 0.0
    },
    {
      "first": 14,
      "second": 17,
      "volume": 0.0
    },
    {
      "first": 14,
      "second": 18,
      "volume": 0.0
    },
    {
      "first": 14,
      "second": 19,
      "volume": 0.0
    },
    {
      "first": 14,
      "second": 20,
      "volume": 0.0
    },
    {
      "first": 14,
      "second": 21,
      "volume": 0.0
    },
    {
      "first": 14,
      "second": 22,
      "volume": 0.0
    },
    {
      "first": 14,
      "second": 23,
      "volume": 0.0
    },
    {
      "first": 14,
      "second": 24,
      "volume": 0.0
    },
    {
      "first": 14,
      "second": 25,
      "volume": 0.0
    },
    {
      "first": 14,
      "second": 26,
      "volume": 0.0
    },
    {
      "first": 14,
      "second": 27,
      "volume": 0.0
    },
    {
      "first": 14,
      "second": 28,
      "volume": 0.0
    },
    {
      "first": 14,
      "second": 29,
      "volume": 0.0
    },
    {
      "first": 14,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 14,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 15,
      "second": 16,
      "volume": 0.0
    },
    {
      "first": 15,
      "second": 17,
      "volume": 0.0
    },
    {
      "first": 15,
      "second": 18,
      "volume": 0.0
    },
    {
      "first": 15,
      "second": 19,
      "volume": 0.0
    },
    {
      "first": 15,
      "second": 20,
      "volume": 0.0
    },
    {
      "first": 15,
      "second": 21,
      "volume": 0.0
    },
    {
      "first": 15,
      "second": 22,
      "volume": 0.0
    },
    {
      "first": 15,
      "second": 23,
      "volume": 0.0
    },
    {
      "first": 15,
      "second": 24,
      "volume": 0.0
    },
    {
      "first": 15,
      "second": 25,
      "volume": 0.0
    },
    {
      "first": 15,
      "second": 26,
      "volume": 0.0
    },
    {
      "first": 15,
      "second": 27,
      "volume": 0.0
    },
    {
      "first": 15,
      "second": 28,
      "volume": 0.0
    },
    {
      "first": 15,
      "second": 29,
      "volume": 0.0
    },
    {
      "first": 15,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 15,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 16,
      "second": 17,
      "volume": 0.0
    },
    {
      "first": 16,
      "second": 18,
      "volume": 0.0
    },
    {
      "first": 16,
      "second": 19,
      "volume": 0.0
    },
    {
      "first": 16,
      "second": 20,
      "volume": 0.0
    },
    {
      "first": 16,
      "second": 21,
      "volume": 0.0
    },
    {
      "first": 16,
      "second": 22,
      "volume": 0.0
    },
    {
      "first": 16,
      "second": 23,
      "volume": 0.0
    },
    {
      "first": 16,
      "second": 24,
      "volume": 0.0
    },
    {
      "first": 16,
      "second": 25,
      "volume": 0.0
    },
    {
      "first": 16,
      "second": 26,
      "volume": 0.0
    },
    {
      "first": 16,
      "second": 27,
      "volume": 0.0
    },
    {
      "first": 16,
      "second": 28,
      "volume": 0.0
    },
    {
      "first": 16,
      "second": 29,
      "volume": 0.0
    },
    {
      "first": 16,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 16,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 17,
      "second": 18,
      "volume": 0.0
    },
    {
      "first": 17,
      "second": 19,
      "volume": 0.0
    },
    {
      "first": 17,
      "second": 20,
      "volume": 0.0
    },
    {
      "first": 17,
      "second": 21,
      "volume": 0.0
    },
    {
      "first": 17,
      "second": 22,
      "volume": 0.0
    },
    {
      "first": 17,
      "second": 23,
      "volume": 0.0
    },
    {
      "first": 17,
      "second": 24,
      "volume": 0.0
    },
    {
      "first": 17,
      "second": 25,
      "volume": 0.0
    },
    {
      "first": 17,
      "second": 26,
      "volume": 0.0
    },
    {
      "first": 17,
      "second": 27,
      "volume": 0.0
    },
    {
      "first": 17,
      "second": 28,
      "volume": 0.0
    },
    {
      "first": 17,
      "second": 29,
      "volume": 0.0
    },
    {
      "first": 17,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 17,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 18,
      "second": 19,
      "volume": 0.0
    },
    {
      "first": 18,
      "second": 20,
      "volume": 0.0
    },
    {
      "first": 18,
      "second": 21,
      "volume": 0.0
    },
    {
      "first": 18,
      "second": 22,
      "volume": 0.0
    },
    {
      "first": 18,
      "second": 23,
      "volume": 0.0
    },
    {
      "first": 18,
      "second": 24,
      "volume": 0.0
    },
    {
      "first": 18,
      "second": 25,
      "volume": 0.0
    },
    {
      "first": 18,
      "second": 26,
      "volume": 0.0
    },
    {
      "first": 18,
      "second": 27,
      "volume": 0.0
    },
    {
      "first": 18,
      "second": 28,
      "volume": 0.0
    },
    {
      "first": 18,
      "second": 29,
      "volume": 0.0
    },
    {
      "first": 18,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 18,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 19,
      "second": 20,
      "volume": 0.0
    },
    {
      "first": 19,
      "second": 21,
      "volume": 0.0
    },
    {
      "first": 19,
      "second": 22,
      "volume": 0.0
    },
    {
      "first": 19,
      "second": 23,
      "volume": 0.0
    },
    {
      "first": 19,
      "second": 24,
      "volume": 0.0
    },
    {
      "first": 19,
      "second": 25,
      "volume": 0.0
    },
    {
      "first": 19,
      "second": 26,
      "volume": 0.0
    },
    {
      "first": 19,
      "second": 27,
      "volume": 0.0
    },
    {
      "first": 19,
      "second": 28,
      "volume": 0.0
    },
    {
      "first": 19,
      "second": 29,
      "volume": 0.0
    },
    {
      "first": 19,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 19,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 20,
      "second": 21,
      "volume": 0.0
    },
    {
      "first": 20,
      "second": 22,
      "volume": 0.0
    },
    {
      "first": 20,
      "second": 23,
      "volume": 0.0
    },
    {
      "first": 20,
      "second": 24,
      "volume": 0.0
    },
    {
      "first": 20,
      "second": 25,
      "volume": 0.0
    },
    {
      "first": 20,
      "second": 26,
      "volume": 0.0
    },
    {
      "first": 20,
      "second": 27,
      "volume": 0.0
    },
    {
      "first": 20,
      "second": 28,
      "volume": 0.0
    },
    {
      "first": 20,
      "second": 29,
      "volume": 0.0
    },
    {
      "first": 20,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 20,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 21,
      "second": 22,
      "volume": 0.0
    },
    {
      "first": 21,
      "second": 23,
      "volume": 0.0
    },
    {
      "first": 21,
      "second": 24,
      "volume": 0.0
    },
    {
      "first": 21,
      "second": 25,
      "volume": 0.0
    },
    {
      "first": 21,
      "second": 26,
      "volume": 0.0
    },
    {
      "first": 21,
      "second": 27,
      "volume": 0.0
    },
    {
      "first": 21,
      "second": 28,
      "volume": 0.0
    },
    {
      "first": 21,
      "second": 29,
      "volume": 0.0
    },
    {
      "first": 21,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 21,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 22,
      "second": 23,
      "volume": 0.0
    },
    {
      "first": 22,
      "second": 24,
      "volume": 0.0
    },
    {
      "first": 22,
      "second": 25,
      "volume": 0.0
    },
    {
      "first": 22,
      "second": 26,
      "volume": 0.0
    },
    {
      "first": 22,
      "second": 27,
      "volume": 0.0
    },
    {
      "first": 22,
      "second": 28,
      "volume": 0.0
    },
    {
      "first": 22,
      "second": 29,
      "volume": 0.0
    },
    {
      "first": 22,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 22,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 23,
      "second": 24,
      "volume": 0.0
    },
    {
      "first": 23,
      "second": 25,
      "volume": 0.0
    },
    {
      "first": 23,
      "second": 26,
      "volume": 0.0
    },
    {
      "first": 23,
      "second": 27,
      "volume": 0.0
    },
    {
      "first": 23,
      "second": 28,
      "volume": 0.0
    },
    {
      "first": 23,
      "second": 29,
      "volume": 0.0
    },
    {
      "first": 23,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 23,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 24,
      "second": 25,
      "volume": 0.0
    },
    {
      "first": 24,
      "second": 26,
      "volume": 0.0
    },
    {
      "first": 24,
      "second": 27,
      "volume": 0.0
    },
    {
      "first": 24,
      "second": 28,
      "volume": 0.0
    },
    {
      "first": 24,
      "second": 29,
      "volume": 0.0
    },
    {
      "first": 24,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 24,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 25,
      "second": 26,
      "volume": 0.0
    },
    {
      "first": 25,
      "second": 27,
      "volume": 0.0
    },
    {
      "first": 25,
      "second": 28,
      "volume": 0.0
    },
    {
      "first": 25,
      "second": 29,
      "volume": 0.0
    },
    {
      "first": 25,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 25,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 26,
      "second": 27,
      "volume": 0.0
    },
    {
      "first": 26,
      "second": 28,
      "volume": 0.0
    },
    {
      "first": 26,
      "second": 29,
      "volume": 0.0
    },
    {
      "first": 26,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 26,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 27,
      "second": 28,
      "volume": 0.0
    },
    {
      "first": 27,
      "second": 29,
      "volume": 0.0
    },
    {
      "first": 27,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 27,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 28,
      "second": 29,
      "volume": 0.0
    },
    {
      "first": 28,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 28,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 29,
      "second": 30,
      "volume": 0.0
    },
    {
      "first": 29,
      "second": 31,
      "volume": 0.0
    },
    {
      "first": 30,
      "second": 31,
      "volume": 0.0
    }
  ]
}
```

### Native parameter changes

| Change | Native / expected volume (mm³) | Result |
| --- | ---: | --- |
| As built | 656050.4498648546 / 656050.450 | PASS |
| travel_mm = 0 mm · [picture](mitcad/edit-01.png) | 656050.4498648546 / 656050.450 | PASS |
| travel_mm = 40 mm · [picture](mitcad/edit-02.png) | 656050.4498648546 / 656050.450 | PASS |
| travel_mm = 20 mm · [picture](mitcad/edit-03.png) | 656050.4498648546 / 656050.450 | PASS |

All local probe coordinates and expected values are in result.json.
