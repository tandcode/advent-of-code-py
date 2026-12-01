
def part1(inp) -> int:
    return total_jolts_with_num(inp, 2)


def part2(inp) -> int:
    return total_jolts_with_num(inp, 12)


def total_jolts_with_num(inp, num) -> int:
    banks = [bank.strip() for bank in inp.split('\n') if bank.strip()]
    total = 0
    for bank in banks:
        prev_v, prev_i = largest_at_range(bank, 0, len(bank) - (num - 1))
        res = str(prev_v)
        for i in range(num - 2, -1, -1):
            next_v, next_i = largest_at_range(bank, prev_i + 1, len(bank) - i)
            prev_v, prev_i = next_v, next_i
            res += str(next_v)
        total += int(res)
    return total


def largest_at_range(bank, range_start, range_end) -> tuple[int, int]:
    maxv = 0
    maxi = 0
    for i in range(range_start, range_end):
        val = int(bank[i])
        if val > maxv:
            maxv = val
            maxi = i
    return maxv, maxi
