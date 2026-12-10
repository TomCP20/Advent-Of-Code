"""Advent of Code - 2026 - Day 10"""


from collections import deque


def get_neighbors(region: list[str], pos: tuple[int, int]):
    x, y = pos
    for dx, dy in [(0, -1), (0, 1), (-1, 0), (1, 0)]:
        nx, ny = x + dx, y + dy
        if 0 <= nx < len(region[0]) and 0 <= ny < len(region) and region[ny][nx] != "#":
            yield (nx, ny)


def bfs(region: list[str], start: tuple[int, int]):
    q = deque([(start, 0)])
    visited = {start}
    while q:
        pos, length = q.pop()
        if region[pos[1]][pos[0]] == "S":
            return length
        for neighbor in get_neighbors(region, pos):
            if neighbor not in visited:
                visited.add(neighbor)
                q.append((neighbor, length+1))
    assert False


def main():
    """Solves Part 1 and 2 of Day 10"""
    with open(0, encoding="utf-8") as f:
        regions = list(map(lambda x: x.splitlines(), f.read().split("\n\n")))

    product = 1
    for region in regions:
        total = 0
        for y, row in enumerate(region):
            for x, char in enumerate(row):
                if char == "@":
                    total += bfs(region, (x, y))
        product *= total
    print(product)


main()
