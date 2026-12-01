"""Advent of Code - 2026 - Day 1"""

from collections import Counter
from math import prod


def main():
    """Solves Part 1 and 2 of Day 1"""
    with open(0, encoding="utf-8") as f:
        counter = Counter(map(int, f.read().splitlines()))
    print(prod(id for id, _ in counter.most_common(3)))
    print(prod(id for id, _ in counter.most_common()[-3:]))


main()
