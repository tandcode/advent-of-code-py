from collections import Counter


def part1(inp) -> int:
    return three_in_order(inp, True)


def part2(inp) -> int:
    return three_in_order(inp, False)


def three_in_order(inp, reverse) -> int:
    lines = inp.split('\n')
    lines = [line.strip() for line in lines if line.strip()]
    count = Counter()
    for id in lines:
        count[int(id)] += 1
    sorted_count = sorted(count.items(), key=lambda x: x[1], reverse=reverse)
    return sorted_count[0][0] * sorted_count[1][0] * sorted_count[2][0]
