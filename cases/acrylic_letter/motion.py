"""Original assembly insertion and retention checks from the CBPF catalog.

The source is the catalog's side_dovetail_reference.py,
inward_jaw_reference.py and rounded_clamp_reference.py. Test the original
insertion paths on the nominal exported solids. A sampled path is not a
continuous clearance proof.
"""

CASES = {
    "acrylic_letter/side-assembly": "side",
    "acrylic_letter/vertical-assembly": "vertical",
    "acrylic_letter/top-assembly": "top",
    "acrylic_letter/top-assembly-loft-pattern": "top",
}


def checks(variant):
    """Describe the moves and fixed parts in each original assembly procedure."""
    if variant == "side":
        fixed = ("Base Frame", "Wooden Slat", "Acrylic Character", "Left Jaw")
        return (
            ("sample", "Right Jaw", fixed, 1, (56,48,40,32,24,16,8,1,0)),
            ("section", "Right Jaw", fixed, 1, 0, -27, 27, 56),
        )
    if variant == "top":
        # The source checks jaw/frame engagement before wood and acrylic.
        return (("sample", "Right Jaw", ("Base Frame",), 0,
                 (-10,-8,-6,-4,-2,-1,-0.5,0)),)
    if variant == "vertical":
        # Insert the bridge vertically, then the jaws from the inside;
        # wood and acrylic are installed afterwards.
        guides = ("Right Rail","Left Rail","Center Bridge","Right Jaw","Left Jaw")
        return (
            ("sample","Right Jaw",("Right Rail","Center Bridge","Left Rail","Left Jaw"),
             0,(-10.1,-8,-6,-4,-2,-1,-0.5,-0.2,0)),
            ("sample","Center Bridge",("Right Rail","Left Rail"),2,(10,6,3,1,0.5,0)),
            ("section","Center Bridge",("Right Rail","Left Rail","Wooden Slat"),2,11.5,10,13,10),
            ("box","Wooden Slat",guides,(-30,-50,0),(30,50,10),(-30,-150,0),(30,50,10)),
            ("box","Acrylic Character",guides,(-30,-26.886,13),(30,26.886,16),
             (-30,-100,13),(30,100,16)),
            ("stop","Right Jaw","Wooden Slat",(-0.5,0,0)),
            ("stop","Right Jaw","Right Rail",(0.5,0,0)),
            ("stop","Right Jaw","Right Rail",(0,0,1)),
        )
    raise ValueError(f"Unknown insertion variant: {variant}")
