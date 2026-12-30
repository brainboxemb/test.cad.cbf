"""Separate geometric correctness from the CAD operation that the translator chooses.

---
rules: [RECT-02, PATTERN-03, CUT-03, MIRROR-02]
"""
from math import pi

from cases.spec import Case
from cases.parameter_edits.verify import rounded

ISSUES = "https://github.com/brainboxemb/lib.py.cad.cbf/issues/"


def cases():
    """Use existing CBF syntax; do not pretend the proposed Feature API exists."""
    yield Case("native_history/rounded-rectangle",
               "Axis-aligned rounded rectangle: check geometry and inspect native rectangle command.",
               *rounded(80,40,10), origin=ISSUES+"57", solids=1, history="rounded_rectangle")
    for name in ("cut-pattern","join-pattern","through-pattern","finished-pattern","mirrored-cut","three-cuts"):
        centers = (20,-20) if name=="mirrored-cut" else (-30,0,30) if name=="three-cuts" else (-30,-10,10,30)
        join = name=="join-pattern"
        finished = name=="finished-pattern"
        volume = 40000 + len(centers)*pi*9*5 if join else 40000-len(centers)*pi*9*10
        if finished:
            volume -= len(centers)*pi*(3+1/3)
        probes = []
        for x in centers:
            probes += [((x,0,7 if join else 0),join),
                       ((x+3.2,0,7 if join else 0),not join),
                       ((x+3.2,0,4.8),not finished)]
        probes += [((0,10,0),True),((0,10,7),False)]
        audit = "feature_mirror" if name=="mirrored-cut" else "direct_cuts" if name=="three-cuts" else "feature_pattern"
        yield Case("native_history/"+name,
                   "Check material and inspect whether the translator repeats operations or bodies.",
                   volume, ((-50,-20,-5),(50,20,10 if join else 5)), tuple(probes),
                   ISSUES+("82" if name in ("mirrored-cut","three-cuts") else "60"),
                   solids=1, history=audit)
