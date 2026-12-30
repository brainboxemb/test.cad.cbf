from cbf import Box, Parameter, Type, this

tilt = Parameter(5, Type.ANGLE)
model = Box(60, 40, 20).draft(tilt, this.side, fixed=this.bottom)
