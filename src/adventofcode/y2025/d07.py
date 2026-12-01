from functools import reduce
from operator import add
from operator import mul
from itertools import groupby
from typing import Callable, Counter

from adventofcode.util.grid import *


def part1(inp) -> int:
    grid = Grid(inp)
    start = grid.find('S')
    buffer = {start}
    ls = [start] # change to linked list
    splits = 0
    def add_to_buffer(c):
        if c and c not in buffer:
            ls.append(c)
            buffer.add(c)
    while buffer:
        nextv = ls[0]
        ls = ls[1:]
        buffer.remove(nextv)
        bot = nextv.bottom()
        if bot and bot.v == '^':
            splits += 1
            add_to_buffer(bot.left())
            add_to_buffer(bot.right())
        elif bot:
            add_to_buffer(bot)

    return splits


def part2(inp) -> int:
    grid = Grid(inp)
    start = grid.find('S')
    ls = Counter()
    ls[start] += 1

    last_len = 0
    while ls:
        last_len = sum(ls.values())
        new_ls = Counter()
        for c in ls:
            bot = c.bottom()
            if bot and bot.v == '^':
                new_ls[bot.left()] += ls[c]
                new_ls[bot.right()] += ls[c]
            elif bot:
                new_ls[bot] += ls[c]
        ls = new_ls
    return last_len
