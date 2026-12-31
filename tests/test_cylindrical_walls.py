"""Test the STEP wall measurements using a simple independent blind hole."""
from OCP.BRepAlgoAPI import BRepAlgoAPI_Cut
from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox, BRepPrimAPI_MakeCylinder
from OCP.gp import gp_Ax2, gp_Dir, gp_Pnt

from verification.cylindrical_walls import inspect_walls


def test_cylindrical_wall_center_radius_and_extent():
    """An identical-radius pin or a bore at the wrong depth cannot pass the full contract."""
    box = BRepPrimAPI_MakeBox(10,10,10).Shape()
    tool = BRepPrimAPI_MakeCylinder(gp_Ax2(gp_Pnt(4,5,2),gp_Dir(0,0,1)),1.5,9).Shape()
    shape = BRepAlgoAPI_Cut(box,tool).Shape()
    rows,errors = inspect_walls(shape,((4,5,1.5,2,10),))
    assert not errors and rows[0]["faces"]>=1
    assert inspect_walls(shape,((4,5,1.5,3,10),))[1]
    assert inspect_walls(shape,((4,5,1.4,2,10),))[1]
    assert inspect_walls(shape,((5,5,1.5,2,10),))[1]
