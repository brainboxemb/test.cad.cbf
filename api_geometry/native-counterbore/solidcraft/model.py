"""Native flat-bottomed counterbores with independent diameter and depth edits."""
from cbf import Box, Counterbore, Parameter

bore_d = Parameter(5)
head_d = Parameter(10)
head_depth = Parameter(2.5)
plate = Box(60, 40, 12)
model = plate.hole(plate.top, d=bore_d, at=[(-15, 0), (15, 0)],
                   head=Counterbore(head_d, depth=head_depth))
