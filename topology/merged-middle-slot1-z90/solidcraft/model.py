from cbf import Box, Edges

left = Box(20, 20, 10).move(x=-20)
middle = Box(20, 20, 10)
right = Box(20, 20, 10).move(x=20)
part = (left + middle) + right
part = part - Box(4, 30, 4).move(z=5)
part = part.rotate(z=90)
model = part.chamfer(0.5, Edges.around(middle.top))
