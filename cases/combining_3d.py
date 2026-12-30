"""Exact orthogonal 3D boolean oracle using rectangular cells, not a CAD kernel."""

import ast
from itertools import product
from math import prod

from cases.spec import Case

EXPRESSIONS = ["a + b + c","(a + b) - c","(a - b) + c","a - (b + c)","a - (b - c)","(a + b) & c","(a & b) + c","(a & b) - c","a & (b + c)","a & (b - c)","(a - b) & c","a & b & c","(a + b) - (c + d)","(a - b) & (c + d)","(a + b) & (c + d)","(a - b) + (c - d)"]
LAYOUTS = [[[[-10,10],[-8,8],[-6,6]],[[-2,15],[-12,3],[-3,8]],[[-14,3],[-2,12],[-9,2]],[[-6,6],[-4,11],[-10,10]]],[[[-20,20],[-15,15],[-5,5]],[[-5,5],[-22,22],[-10,10]],[[-12,15],[-3,7],[-12,12]],[[-18,18],[-10,10],[-2,8]]],[[[-16,8],[-9,15],[-7,9]],[[-8,16],[-16,6],[-2,11]],[[-20,1],[-5,9],[-11,3]],[[-5,13],[-12,10],[-8,1]]]]


class EmptyOperand(Exception):
    """The documented CBF contract refuses an empty intermediate solid."""


def evaluate(node, values):
    """Evaluate the Python expression using sets of cell indices."""
    if isinstance(node, ast.Name):
        return values[node.id]
    left = evaluate(node.left, values)
    right = evaluate(node.right, values)
    if isinstance(node.op, ast.Add):
        result = left | right
    elif isinstance(node.op, ast.Sub):
        result = left - right
    elif isinstance(node.op, ast.BitAnd):
        result = left & right
    else:
        raise ValueError(f"Unknown operator: {node.op}")
    if not result:
        raise EmptyOperand
    return result


def cells_for(layout):
    """Partition space at every box boundary; every cell is entirely in or out."""
    axes = [sorted({value for box in layout for value in box[axis]}) for axis in range(3)]
    intervals = [list(zip(axis[:-1], axis[1:], strict=True)) for axis in axes]
    cells = list(product(*intervals))
    centers = [tuple((lo+hi)/2 for lo,hi in cell) for cell in cells]
    values = {
        key: {i for i, center in enumerate(centers)
              if all(lo < v < hi for v,(lo,hi) in zip(center,box,strict=True))}
        for key,box in zip("abcd",layout,strict=True)
    }
    return cells, centers, values


def cases():
    """Check all cells, not only volume; cavities and isolated pieces cannot hide."""
    for layout_index, layout in enumerate(LAYOUTS, 1):
        cells, centers, values = cells_for(layout)
        lines = ["from cbf import Box"]
        for key,box in zip("abcd",layout,strict=True):
            dimensions = [hi-lo for lo,hi in box]
            x,y,z = [(hi+lo)/2 for lo,hi in box]
            lines.append(f"{key} = Box({', '.join(map(str,dimensions))}).move(x={x}, y={y}, z={z})")
        for number,expression in enumerate(EXPRESSIONS,1):
            try:
                occupied = evaluate(ast.parse(expression,mode="eval").body,values)
            except EmptyOperand:
                continue
            volume = sum(prod(hi-lo for lo,hi in cells[i]) for i in occupied)
            bounds = (
                tuple(min(cells[i][axis][0] for i in occupied) for axis in range(3)),
                tuple(max(cells[i][axis][1] for i in occupied) for axis in range(3)),
            )
            yield Case(
                f"combining_3d/layout-{layout_index}-sequence-{number:02}",
                f"Check every rectangular material cell for {expression}.",
                "\n".join(lines+[f"model = {expression}"])+"\n",
                volume, bounds, tuple((point,i in occupied) for i,point in enumerate(centers)),
            )
