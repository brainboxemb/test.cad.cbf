from cbf import Box, Edges

plate = Box(60, 40, 10)
model = (plate - Box(20, 60, 20).move(x=30)).fillet(1, Edges.between(plate.top, plate.right))
