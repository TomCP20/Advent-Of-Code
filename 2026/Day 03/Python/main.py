"""Advent of Code - 2026 - Day 3"""

from itertools import combinations

Point = tuple[int, int]


def part_1(trees: set[Point]):
    """Solves Part 1"""
    w = max(p[0] for p in trees) + 1
    h = max(p[1] for p in trees) + 1
    count = 0
    for x, y in trees:
        for Δ in range(1, min(h - y, w - x)):
            count += trees >= {(x + Δ, y), (x, y + Δ), (x + Δ, y + Δ)}
    return count


def part_2(trees: set[Point]):
    """Solves Part 2"""
    squares: set[frozenset[Point]] = set()
    for a, b in combinations(trees, 2):
        Δ = (b[0] - a[0], b[1] - a[1])
        c = (b[0] - Δ[1], b[1] + Δ[0])
        d = (a[0] - Δ[1], a[1] + Δ[0])
        if trees >= {c, d}:
            squares.add(frozenset({a, b, c, d}))
    return len(squares)


def main():
    """Solves Part 1 and 2 of Day 3"""
    with open(0, encoding="utf-8") as f:
        grid = f.read().splitlines()

    trees: set[Point] = set()
    for y, line in enumerate(grid):
        for x, p in enumerate(line):
            if p == "#":
                trees.add((x, y))

    print(part_1(trees))
    print(part_2(trees))


main()
