import itertools
import re
from functools import reduce, cache
from typing import Counter



def part1(inp) -> int:
    return calc_paths(inp, 'you', 'out')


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
