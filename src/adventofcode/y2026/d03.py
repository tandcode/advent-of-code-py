from typing import Optional

from adventofcode.util.grid import Grid


def count_squares(c):
    if not is_tree(c):
        return 0
    squares = 0
    max_d = c.grid.width() - c.x
    for d in range(1, max_d):
        if all(is_tree(cur) for cur in [c.next(dx=d), c.next(dy=d), c.next(d, d)]):
            squares += 1
    return squares

def count_rotated_squares(c):
    if not is_tree(c):
        return 0
    squares = 0
    max_x_d = c.grid.width() - c.x
    max_y_d = c.grid.height() - c.y
    for dx in range(1, max_x_d):
        for dy in range(0, max_y_d):
            if is_tree(c.next(dx, dy)):
                dy_ = [c.next(-dy, dx), c.next(dx - dy, dx + dy)]
                if all(is_tree(cur) for cur in dy_):
                    squares += 1
    return squares


def is_tree(c: Optional[Grid.Cell]) -> bool:
    return c is not None and c.v is '#'


def part1(inp) -> int:
    grid = Grid(inp)
    squares = 0
    for c in grid:
        squares += count_squares(c)

    return squares


def part2(inp) -> int:
    grid = Grid(inp)
    squares = 0
    for c in grid:
        squares += count_rotated_squares(c)

    return squares
