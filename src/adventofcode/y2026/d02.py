from collections import Counter
from typing import Any


def part1(inp) -> int:
    return travel_distance(inp)


def part2(inp) -> int:
    return max_travel_distance(inp)

length = 6
ind = list('roygbv')
pos = {c: i for i, c in enumerate(ind)}

def travel_distance(inp) -> int:
    input = inp.strip()
    dist = 0
    prev = 'r'
    for cur in input:
        if cur == prev:
            loc_dist = length
        else:
            loc_dist = distance(cur, prev)
        prev = cur
        dist += loc_dist

    return dist


def distance(cur, prev: str | Any) -> int:
    cur_p = pos[cur]
    prev_p = pos[prev]
    loc_dist = abs(cur_p - prev_p)
    if prev_p > cur_p:
        loc_dist = length - loc_dist
    return loc_dist


def max_travel_distance(inp) -> int:
    input = list(inp.strip())
    count = Counter(input)
    count['r'] += 1
    dist = 0
    prev = 'r'
    visited = set()
    while True:
        if prev in visited:
            break
        dist += (count[prev] - 1) * length
        visited.add(prev)
        cur = previous(prev)
        for _ in range(0, len(ind)):
            if cur in count and cur not in visited:
                dist += distance(cur, prev)
                break
            else:
                cur = previous(cur)
        if cur not in count:
            cur = None
        prev = cur
        if cur is None:
            break

    return dist


def previous(prev: str) -> str:
    return ind[5 if pos[prev] == 0 else pos[prev] - 1]
