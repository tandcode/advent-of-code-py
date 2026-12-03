from collections import Counter
from itertools import pairwise


def part1(inp) -> int:
    return travel_distance(inp)


def part2(inp) -> int:
    return max_travel_distance(inp)

pos = {c: i for i, c in enumerate('roygbv')}
length = len(pos)

def travel_distance(inp) -> int:
    input = 'r' + inp.strip()
    dist = 0
    for prev, cur in pairwise(input):
        dist += distance(cur, prev)

    return dist


def distance(cur: str, prev: str) -> int:
    return length if cur == prev  else ((pos[cur] - pos[prev]) + length) % length


def max_travel_distance(inp) -> int:
    input = list(inp.strip())
    count = Counter(input)
    count['r'] += 1
    dist = 0
    in_order = [ x for x, _ in sorted(count.items(), key=lambda a: length - pos[a[0]] % length)]
    for prev, cur in pairwise(in_order):
        dist += (count[prev] - 1) * length
        dist += distance(cur, prev)
    dist += (count[in_order[-1]] - 1) * length

    return dist
