from cbf import Box, Cylinder, Linear

left = Box(20, 20, 10).move(x=-20)
middle = Box(20, 20, 10)
right = Box(20, 20, 10).move(x=20)
tray = ((left + middle) + right).shell(2, open=middle.top)
seed = Cylinder(d=4, h=20).move(x=-20)
model = tray - seed.pattern(Linear(3, x=20))
