"""Advent of Code - 2026 - Day 10"""

from collections import deque
import heapq
import math

type Point = tuple[int, int]
type Points = tuple[Point, ...]

DIRS = [(0, -1), (0, 1), (-1, 0), (1, 0)]


def try_move(region_map: dict[Point, str], x: int, y: int, dx: int, dy: int):
    return n if (n := (x + dx, y + dy)) in region_map else (x, y)


def bfs(region_map: dict[Point, str], start: Point):
    dist = {start: 0}
    q = deque([start])
    while q:
        node = q.popleft()
        x, y = node
        for dx, dy in DIRS:
            if (neighbor := (x + dx, y + dy)) in region_map and neighbor not in dist:
                dist[neighbor] = dist[node] + 1
                q.append(neighbor)
    return dist


def a_star(region_map: dict[Point, str], dist: dict[Point, int], start: Points):

    def h(n: Points):
        return max(dist[s] for s in n)

    counter = 0
    open_heap = [(h(start), counter, start)]
    g_score = {start: 0}
    closed: set[Points] = set()

    while open_heap:
        _, _, current = heapq.heappop(open_heap)

        if current in closed:
            continue

        if all(region_map[p] == "S" for p in current):
            return g_score[current]

        closed.add(current)

        for dx, dy in DIRS:
            neighbor = tuple(
                n if (n := (x + dx, y + dy)) in region_map else (x, y)
                for x, y in current
            )
            if neighbor in closed:
                continue
            tentative_g_score = g_score[current] + 1
            if tentative_g_score < g_score.get(neighbor, math.inf):
                g_score[neighbor] = tentative_g_score
                counter += 1
                f_score = tentative_g_score + h(neighbor)
                heapq.heappush(open_heap, ((f_score, counter, neighbor)))
    assert False


def main():
    """Solves Part 1 and 2 of Day 10"""
    with open(0, encoding="utf-8") as f:
        regions = list(map(lambda x: x.splitlines(), f.read().split("\n\n")))

    product_1 = 1
    product_2 = 1
    for region in regions:
        region_map = {
            (x, y): c for y, r in enumerate(region) for x, c in enumerate(r) if c != "#"
        }
        shelters = tuple(p for p, c in region_map.items() if c == "S")
        dist: dict[Point, int] = {}
        for shelter in shelters:
            dist |= bfs(region_map, shelter)
        robots = tuple(p for p, c in region_map.items() if c == "@")
        product_1 *= sum(dist[robot] for robot in robots)
        product_2 *= a_star(region_map, dist, robots)
    print(product_1)
    print(product_2)


main()
