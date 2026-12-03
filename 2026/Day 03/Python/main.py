"""Advent of Code - 2026 - Day 3"""


def main():
    """Solves Part 1 and 2 of Day 3"""
    with open(0, encoding="utf-8") as f:
        grid = f.read().splitlines()

    h = len(grid)
    w = len(grid[0])

    trees: set[tuple[int, int]] = set()

    count = 0
    for y, line in enumerate(grid):
        for x, p in enumerate(line):
            if p == "#":
                trees.add((x, y))

    for x, y in trees:
        for Δ in range(1, min(h - y, w - x)):
            count += trees >= {(x + Δ, y), (x, y + Δ), (x + Δ, y + Δ)}

    print(count)


main()
