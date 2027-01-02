# Patterned sketch extrusion

Unlike the separate circle entities in multi_region_extrusion, these cases use one circle and a linked linear sketch pattern. One symmetric extrusion joins or cuts three half cylinders on a centered 40 × 60 × 40 stock. Independent volume, bounds and material probes check the three locations, gaps and ends. Change diameter, pitch and length and restore each dimension. Run both backends. Do not expand the pattern into individually authored circles.

Reproduction of the modeling intent in CBPF issue #1203.
