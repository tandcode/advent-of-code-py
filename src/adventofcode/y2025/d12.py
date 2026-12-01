import itertools
import re
from functools import reduce, cache
from typing import Counter



def part1(inp) -> int:
    segments = inp.strip().split("\n\n")
    presents = [ p.split("\n")[1:] for p in segments[:-1]]
    presents_count = [ len([ c for c in list(itertools.chain.from_iterable(p)) if c == '#']) for p in presents]
    shape_with_pres = []
    for segment in segments[-1].split("\n"):
        shape, pres_num = segment.split(": ")
        shape = tuple(map(int, shape.split('x')))
        pres_num = list(map(int, pres_num.split()))
        shape_with_pres.append((shape, pres_num))
    res = 0
    for shape, pres_nums in shape_with_pres:
        max_size = shape[0] * shape[1]
        total_size = 0
        for i in range(len(pres_nums)):
            total_pres_size = pres_nums[i] * presents_count[i]
            total_size += total_pres_size
        if total_size <= max_size:
            res += 1
    return res


def part2(inp) -> int:
    return calc_paths(inp, 'svr', 'out', frozenset({'fft', 'dac'}))


def calc_paths(inp, start, end, *args) -> int:
    conn = {}
    for line in inp.strip().split("\n"):
        key, values = line.strip().split(': ')
        vals = values.split()
        conn[key] = set(vals)

    if len(args) > 0:
        to_visit = args[0]
    else:
        to_visit = frozenset()

    @cache
    def count_paths(a_start: str, an_end: str, to_visit_s: frozenset[str]):
        new_to_visit = to_visit_s
        if a_start in to_visit_s:
            new_to_visit = frozenset(v for v in to_visit_s if v != a_start)
        if a_start == an_end:
            return 0 if new_to_visit else 1
        total_paths = 0
        for next_val in conn.get(a_start, []):
            total_paths += count_paths(next_val, an_end, new_to_visit)
        return total_paths

    return count_paths(start, end, to_visit)
