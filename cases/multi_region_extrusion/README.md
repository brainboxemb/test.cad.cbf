# Complete multi-region extrusion

One XZ sketch has three separate Ø4 circles at X=-20 and Z=-8,0,8. A 40 mm symmetric extrusion spans Y=-20..20. Standalone creation must produce three closed bodies. Applied to the centered 40 × 60 × 30 stock, the same extrusion adds or removes three half cylinders and leaves one closed body. Check body count, independent volume, bounds, material on both sides of the wall, each rib end, gaps and diameter/length edits. Do not divide the sketch into separate features to make either backend pass.

Related CBPF issue #440 and catalog PR #693. These are expected results, not claims about current CBF support.
