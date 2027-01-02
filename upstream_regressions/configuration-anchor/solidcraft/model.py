"""Original CBF issue #97: configuration with an invariant front anchor."""
from cbf import Anchor, Box, Configuration, Configurations, Parameter

guide = Parameter(6)
room = Box(10, guide + 1 - 2.3, 5, anchor=Anchor.FRONT_BOTTOM).at(y=2.3)
model = Configurations(
    room, Configuration("Small", guide=4), Configuration("Medium"), active="Medium"
)
