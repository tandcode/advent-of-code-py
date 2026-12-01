import itertools
from functools import reduce
from math import sqrt
from operator import mul

from adventofcode.util.grid import *

@dataclass(eq=True, frozen=True)
class Conn:
    start: tuple[int, int]
    end: tuple[int, int]

    @property
    def area(self):
        return (abs(self.start[0] - self.end[0]) + 1) * (abs(self.start[1] - self.end[1]) + 1)

def part1(inp) -> int:
    coords = [tuple(map(int, line.split(','))) for line in inp.strip().split('\n')]
    pairs = [Conn(o, t) for o, t in (list(itertools.combinations(coords, 2)))]
    return max(p.area for p in pairs)


def p_inside_polygon(c, edges):
    crosses = 0
    c_shifted = (c[0] + 0.5, c[1] + 0.5)
    for e in edges:
        # if on edge -> true
        if e[0][0] == e[1][0]:  # vertical edge
            low = e[0] if e[0][1] < e[1][1] else e[1]
            high = e[1] if e[0][1] < e[1][1] else e[0]
            if c[0] == low[0] and low[1] <= c[1] <= high[1]:
                return True

            if low[1] <= c_shifted[1] <= high[1]:
                if c_shifted[0] < low[0]:
                    crosses += 1
    return crosses % 2 == 1


def inside_polygon(c, edges) -> bool:
    x0 = min(c.start[0], c.end[0])
    x1 = max(c.start[0], c.end[0])
    y0 = min(c.start[1], c.end[1])
    y1 = max(c.start[1], c.end[1])

    for e in edges:
        if e[0][0] == e[1][0]:  # vertical edge
            low = e[0] if e[0][1] < e[1][1] else e[1]
            high = e[1] if e[0][1] < e[1][1] else e[0]
            if high[1] > y0 and low[1] < y1:
                if x0 < low[0] < x1:
                    return False
        else: # horizontal edge
            low = e[0] if e[0][0] < e[1][0] else e[1]
            high = e[1] if e[0][0] < e[1][0] else e[0]
            if high[0] > x0 and low[0] < x1:
                if y0 < low[1] < y1:
                    return False

    c1 = (c.start[0], c.end[1])
    c2 = (c.end[0], c.start[1])

    inside1 = p_inside_polygon(c1, edges)
    inside2 = p_inside_polygon(c2, edges)
    edges_ = inside1 and inside2
    return edges_


def part2(inp) -> int:
    coords = [tuple(map(int, line.split(','))) for line in inp.strip().split('\n')]
    edges = [(coords[i], coords[i+1]) for i in range(len(coords)-1)]
    edges.append((coords[-1], coords[0]))

    pairs_raw = sorted([Conn(o, t) for o, t in (list(itertools.combinations(coords, 2)))], key=lambda con: con.area, reverse=True)
    for i in range(len(pairs_raw)):
        p = pairs_raw[i]
        if inside_polygon(p, edges):
            return p.area
    return 0
