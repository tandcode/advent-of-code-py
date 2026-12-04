import re
from dataclasses import dataclass, field
from typing import Optional


class Grid:

    def __init__(self, inp, ignore_spaces=False, strip_lines=True):
        if isinstance(inp, str):
            self.ignore_spaces = ignore_spaces
            self.strip_lines = strip_lines
            self.grid = [self.parse_line(line) for line in inp.split('\n') if line.strip()]
        elif isinstance(inp, list):
            self.grid = inp
        else:
            raise ValueError("Indexing expects a tuple (x, y)")

    def parse_line(self, line: str) -> list:
        line_formated = line.strip() if self.strip_lines else line
        if self.ignore_spaces:
            return re.split(r'\s+', line_formated)
        return list(line_formated)

    def contains(self, *args) -> bool:
        match args:
            case [(x, y)]: pass
            case (x, y): pass
            case _: raise ValueError("contains expects either (x, y) or a tuple (x, y)")
        return 0 <= x < len(self.grid[0]) and 0 <= y < len(self.grid)

    def __getitem__(self, pos):
        if isinstance(pos, tuple) and len(pos) == 2:
            x, y = pos
        else:
            raise ValueError("Indexing expects a tuple (x, y)")
        # Handle valid index ranges
        if self.contains(pos):
            return self.grid[y][x]
        else:
            raise IndexError("Position out of range")

    def cols(self) -> list[list]:
        return [[self.grid[y][x] for y in range(len(self.grid))] for x in range(len(self.grid[0]))]

    def lines(self) -> list[list['Cell']]:
        return [[Grid.Cell(self, v, x, y) for x, v in enumerate(row)] for y, row in enumerate(self.grid)]

    def __setitem__(self, pos, value):
        if isinstance(pos, tuple) and len(pos) == 2:
            x, y = pos
        else:
            raise ValueError("Indexing expects a tuple (x, y)")
        # Handle valid index ranges
        if self.contains(pos):
            self.grid[y][x] = value
        else:
            raise IndexError("Position out of range")

    @dataclass(eq=True, frozen=True)
    class Cell:
        grid: 'Grid' = field(compare=False, repr=False)
        v: object = field(compare=False)
        x: int
        y: int

        @property
        def pos(self) -> tuple:
            return self.x, self.y

        def __lt__(self, other):
            if not isinstance(other, Grid.Cell):
                return NotImplemented
            return (self.y, self.x) < (other.y, other.x)

        def __gt__(self, other):
            if not isinstance(other, Grid.Cell):
                return NotImplemented
            return (self.y, self.x) > (other.y, other.x)

        def top(self) -> Optional['Grid.Cell']:
            return self.next(self.x, self.y - 1)

        def bottom(self) -> Optional['Grid.Cell']:
            return self.next(self.x, self.y + 1)

        def left(self) -> Optional['Grid.Cell']:
            return self.next(self.x - 1, self.y)

        def right(self) -> Optional['Grid.Cell']:
            return self.next(self.x + 1, self.y)

        def next(self, dx: Optional[int] = None, dy: Optional[int] = None) -> Optional['Grid.Cell']:
            if dx is None:
                dx = 0
            if dy is None:
                dy = 0
            xx = self.x + dx
            yy = self.y + dy
            if self.grid.contains((xx, yy)):
                next_v = self.grid[(xx, yy)]
                return Grid.Cell(self.grid, next_v, xx, yy)
            return None

        def neighbors(self, *args):
            match args:
                case (v,) if isinstance(v, str):
                    filter_v = v
                case ():
                    filter_v = None
                case _:
                    raise ValueError("neighbours expects either filter string or no arguments")
            indexes = [
                (self.x - 1, self.y - 1),
                (self.x, self.y - 1),
                (self.x + 1, self.y - 1),
                (self.x + 1, self.y),
                (self.x + 1, self.y + 1),
                (self.x, self.y + 1),
                (self.x - 1, self.y + 1),
                (self.x - 1, self.y)
            ]
            raw_neighbours = [ind for ind in indexes if self.grid.contains(ind)]
            filtered_neighbours = [ind for ind in raw_neighbours if not filter_v or self.grid[ind] == filter_v]
            return filtered_neighbours

    def __iter__(self):
        for y in range(len(self.grid)):
            for x in range(len(self.grid[0])):
                yield Grid.Cell(self, self.grid[y][x], x, y)

    def find(self, param) -> Optional[Cell]:
        for cell in self:
            if cell.v == param:
                return cell
        return None

    def height(self):
        return len(self.grid)

    def width(self):
        return len(self.grid[0])

    def grid_str(self) -> str:
        return '\n'.join(''.join(str(cell) for cell in row) for row in self.grid)

    @classmethod
    def from_points(cls, coords, value='#', fill=' '):
        max_x = max(c[0] for c in coords)
        max_y = max(c[1] for c in coords)
        grid = cls.fill(fill, max_x + 1, max_y + 1)
        for c in coords:
            grid[c] = value
        return  grid

    @classmethod
    def fill(cls, fill, width, height):
        return cls([[fill for _ in range(width)] for _ in range(height)])
