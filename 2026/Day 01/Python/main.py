"""Advent of Code - 2026 - Day 1"""

from collections import Counter


def main():
    """Solves Part 1 and 2 of Day 1"""
    with open(0, encoding="utf-8") as f:
        counter = Counter(map(int, f.read().splitlines()))
    (a, _), (b, _), (c, _) = counter.most_common(3)
    print(a * b * c)
    (x, _), (y, _), (z, _) = counter.most_common()[:-4:-1]
    print(x * y * z)


main()
