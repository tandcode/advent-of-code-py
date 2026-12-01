import itertools
from functools import reduce
from math import sqrt
from operator import mul

from adventofcode.util.grid import *


@dataclass(eq=True, frozen=True)
class Conn:
    from_c: tuple[int, int, int]
    to_c: tuple[int, int, int]

    @property
    def dist(self):
        return sqrt((self.from_c[0] - self.to_c[0]) ** 2 +
                    (self.from_c[1] - self.to_c[1]) ** 2 +
                    (self.from_c[2] - self.to_c[2]) ** 2)

# todo refactor
def part1(inp, iters=10) -> int:
    coords = [tuple(map(int, line.split(','))) for line in inp.strip().split('\n')]
    pairs = sorted([Conn(o, t) for o, t in (list(itertools.combinations(coords, 2)))], key=lambda con: con.dist)

    coord_to_circuit: dict[tuple, set] = {}
    i = 0
    for p in pairs:
        i += 1
        a_set = set()
        from_set: set = coord_to_circuit.setdefault(p.from_c, a_set)
        from_set.add(p.to_c)
        to_set: set = coord_to_circuit.setdefault(p.to_c, a_set)
        to_set.add(p.from_c)
        # merge
        if from_set != to_set:
            merged = from_set.union(to_set)
            for c in merged:
                coord_to_circuit[c] = merged
        if i == iters:
            break

    circutits_set = []
    for circuit in coord_to_circuit.values():
        if circuit not in circutits_set:
            circutits_set.append(circuit)
    sets_sorted = sorted(circutits_set, key=len, reverse=True)
    res = reduce(mul, [len(s) for s in sets_sorted][:3])
    return res


def part2(inp) -> int:
    sets_sorted = sorted_circuits(inp, iters=-1)
    res = list(sets_sorted[0])
    return res[0][0] * res[-1][0]


def sorted_circuits(inp, iters) -> list:
    coords = [tuple(map(int, line.split(','))) for line in inp.strip().split('\n')]
    pairs = sorted([Conn(o, t) for o, t in (list(itertools.combinations(coords, 2)))], key=lambda con: con.dist)

    coord_to_circuit: dict[tuple, dict] = {}
    i = 0
    for p in pairs:
        i += 1
        a_set = {}
        from_set = coord_to_circuit.setdefault(p.from_c, a_set)
        from_set[p.to_c] = None
        to_set = coord_to_circuit.setdefault(p.to_c, a_set)
        to_set[p.from_c] = None
        if from_set != to_set:
            merged = from_set
            for item in to_set.keys():
                merged[item] = None
                coord_to_circuit[item] = merged
        if i == iters:
            break

    circutits_set = []
    for circuit in coord_to_circuit.values():
        if circuit not in circutits_set:
            circutits_set.append(circuit)
    sets_sorted = sorted(circutits_set, key=len, reverse=True)
    return sets_sorted
