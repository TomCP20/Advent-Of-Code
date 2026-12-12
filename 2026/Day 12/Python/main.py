"""Advent of Code - 2026 - Day 12"""

from collections import deque
from math import isqrt

type Point = tuple[int, int]

DIRS = L, R, U, D = [(-1, 0), (1, 0), (0, -1), (0, 1)]


def parse(lines: str):
    """parse part of the input"""
    return {
        (x, y): ch
        for y, l in enumerate(lines.splitlines())
        for x, ch in enumerate(l)
        if ch != "#"
    }


def collapse(
    room: dict[Point, str],
    steps: dict[str, dict[Point, dict[Point, int]]],
    doors: dict[Point, tuple[Point, Point]],
    direction: Point,
):
    """Collapses the rooms"""
    dist: dict[tuple[Point, Point], int] = {}
    queue = deque([(doors[direction], 0)])

    while queue:
        u, cost = queue.popleft()
        if u in dist and cost >= dist[u]:
            continue
        p, d, dist[u] = *u, cost
        n: Point = (p[0] + d[0], p[1] + d[1])
        if n in room:
            queue.append(((n, (-d[0], -d[1])), cost + 1))
        for e, c in steps[room[p]][d].items():
            queue.append(((p, e), cost + c))

    return {e: dist[u] for e, u in doors.items() if e != direction and u in dist}


def main():
    """Solves Day 12"""
    with open(0, encoding="utf-8") as f:
        raw_rooms = f.read().split("\n\n\n")
    rec: dict[str, dict[Point, str]] = {}
    mun: dict[str, dict[Point, str]] = {}
    for raw_room in raw_rooms:
        a, b, c = raw_room.split("\n\n")
        rec[a[6]] = parse(b)
        mun[a[6]] = parse(c)
    size = isqrt(len(rec["T"]))

    doors = {
        L: ((0, size // 2), L),
        R: ((size - 1, size // 2), R),
        U: ((size // 2, 0), U),
        D: ((size // 2, size - 1), D),
    }
    steps = {".": {d: {e: 0 for e in DIRS} for d in DIRS}}

    for rooms in [mun] + [rec] * 9:
        steps = {
            name: {d: collapse(room, steps, doors, d) for d in DIRS}
            for name, room in rooms.items()
        }

    print(steps["T"][L][R])


main()
