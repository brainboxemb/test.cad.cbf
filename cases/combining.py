"""Nested boolean operations on boxes, with a separate integer interval oracle."""

from cases.spec import Case

EXPRESSIONS = ["a + b + c","(a + b) - c","(a - b) + c","a - (b + c)","a - (b - c)","(a + b) & c","(a & b) + c","(a & b) - c","a & (b + c)","a & (b - c)","(a - b) & c","a - b - c","a + (b - c)","(a + b) - (c + d)","(a - b) + (c - d)","(a - b) & (c + d)","(a + b) & (c + d)"]
LAYOUTS = [[[-20,20],[5,25],[-15,10],[12,17]],[[-20,20],[-8,8],[2,26],[-16,-12]],[[-20,20],[-24,4],[-7,16],[10,24]],[[-20,20],[-5,5],[-18,18],[-14,-10]]]


def cases():
    """Check all occupied x cells and gaps, not just the total volume."""
    for layout_index, layout in enumerate(LAYOUTS):
        cells = {key: set(range(lo, hi)) for key, (lo, hi) in zip("abcd", layout)}
        lines = [
            f"{key} = Box({hi-lo}, 20, 10).move(x={(lo+hi)/2})"
            for key, (lo, hi) in zip("abcd", layout)
        ]
        for number, expression in enumerate(EXPRESSIONS):
            # Preserve Python precedence: set union uses |, which has different
            # precedence from +. All mixed expressions explicitly use parentheses.
            occupied = eval(expression.replace("+", "|"), {"__builtins__": {}}, cells)
            if not occupied:
                continue
            points = tuple(((x + 0.5, 0, 0), x in occupied) for x in range(-27, 28))
            source = "from cbf import Box\n" + "\n".join(lines) + "\nmodel = " + expression + "\n"
            if layout_index == 3 and number in (4, 12):
                # b is fully removed by c. CBF refuses to use an empty solid
                # as an operand (ARCH-COMBINE-01), rather than simplifying it.
                yield Case(
                    f"combining/layout-{layout_index+1}-sequence-{number+1:02}",
                    "Refuse a subsequent operation with a completely removed operand.",
                    source, error="Nothing is left",
                )
                continue
            yield Case(
                f"combining/layout-{layout_index+1}-sequence-{number+1:02}",
                f"Check the material of {expression} at each x cell, including gaps.",
                source, len(occupied)*200,
                ((min(occupied), -10, -5), (max(occupied)+1, 10, 5)),
                points,
            )
