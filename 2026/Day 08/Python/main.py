"""Advent of Code - 2026 - Day 8"""

from math import ceil, sqrt


def main():
    """Solves Part 1 and 2 of Day 8"""
    with open(0, encoding="utf-8") as f:
        line1, line2, line3 = f.read().splitlines()
    seed = line1[6:]
    start = int(line2[16:])
    length = int(line3[17:])

    print("".join(get_password_i(seed, i) for i in range(start, start + length)))
    start += 100000000000000
    print("".join(get_password_i(seed, i) for i in range(start, start + length)))


def get_password_i(seed: str, i: int) -> str:
    """Get the ith character in the password (1 based index)"""
    if i < len(seed):
        return seed[i-1]
    x = i - len(seed)
    # n of the smallest triangle number larger thatn x
    n = ceil((sqrt(1 + 8 * x) - 1) / 2)
    t = n * (n + 1) // 2
    # index of where the ith character was copied from
    o = t + n - x
    return get_password_i(seed, o)


main()
