from itertools import combinations
from typing import Optional

from adventofcode.util.grid import Grid


def is_tree(c: Optional[Grid.Cell]) -> bool:
    return c is not None and c.v is '#'

def part1(inp) -> int:
    grid = Grid(inp)
    squares = 0
    for l in grid.lines():
        tree_pairs = combinations([c for c in l if is_tree(c)], 2)
        for [t1, t2] in tree_pairs:
            dx = t2.x - t1.x
            if all(is_tree(cur) for cur in [t1.next(dy=dx), t2.next(dy=dx)]):
                squares += 1

    return squares

def part2(inp) -> int:
    grid = Grid(inp)
    squares = 0
    trees = [c for c in grid if is_tree(c)]
    tree_pairs = [pair for pair in combinations([c for c in trees if is_tree(c)], 2) if pair[1].x >= pair[0].x and pair[1].y > pair[0].y]
    for [t1, t2] in tree_pairs:
        dx = t2.x - t1.x
        dy = t2.y - t1.y
        if all(is_tree(cur) for cur in [t1.next(-dy, dx), t1.next(dx - dy, dx + dy)]):
            squares += 1

    return squares
