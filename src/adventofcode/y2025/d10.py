import itertools
import re
from functools import reduce
from typing import Counter



def parse(inp):
    res = []
    for line in inp.strip().split('\n'):
        match = re.match(r"\[([.#]+)] ([\d, ()]+) \{([\d,]+)}", line.strip())
        indicator = match.group(1)
        buttons = [tuple(map(int, b.strip('()').split(','))) for b in match.group(2).split()]
        joltage = tuple(map(int, match.group(3).split(',')))
        res.append((indicator, buttons, joltage))
    return res

def indices_to_bitmask(buttons):
    bitmask = 0
    for b in buttons:
        bitmask |= (1 << b)
    return bitmask

def part1(inp) -> int:
    inputs = parse(inp)
    res = 0
    for indicator, buttons, joltage in inputs:
        buttons_masks = [indices_to_bitmask(but) for but in buttons]
        indic_mask = indices_to_bitmask([i for i, c in enumerate(indicator) if c == '#'])
        i = 1
        keep_looking = True
        while keep_looking:
            combs = list(itertools.combinations(buttons_masks, i))
            for comb in combs:
                semires = reduce(lambda a, b: a ^ b, comb, indic_mask)
                if semires == 0:
                    res += i
                    keep_looking = False
                    break
            i+=1
    return res

def part2(inp) -> int:
    inputs = parse(inp)
    res = 0
    for indicator, buttons, joltage in inputs:
        buttons_masks = [indices_to_bitmask(but) for but in buttons]
        indic_mask = indices_to_bitmask([i for i, c in enumerate(indicator) if c == '#'])
        i = 1
        keep_looking = True
        while keep_looking:
            combinations = list(itertools.combinations(buttons, i))
            filtcombs = filtCombs(combinations, len(joltage))
            for comb in filtcombs:
                flat = sorted(list(itertools.chain.from_iterable(comb)))
                counter = Counter(flat)
                v_to_groups = {}
                for c in comb:
                    for v in c:
                        v_to_groups.setdefault(v, set()).add(c)

                numv=[0]*len(joltage)
                visited_groups = set()
                stop = False
                for v, count in counter.items():
                    for gr in v_to_groups[v]:
                        if gr in visited_groups:
                            continue
                        visited_groups.add(gr)
                        for ind in gr:
                            numv[ind] += joltage[ind]
                    for i in range(len(numv)):
                        if numv[i] > joltage[i]:
                            stop = True
                            break
                    if stop:
                        break
                if stop:
                    continue
                keep_looking = False;
            i += 1
    return res


def filtCombs(combinations, inds):
    filtcombs = []
    for c in combinations:
        buts = set()
        for but in c:
            buts.update(but)
        if len(buts) == inds:
            filtcombs.append(c)
    return filtcombs
