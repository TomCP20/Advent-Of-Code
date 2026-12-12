"""Advent of Code - 2026 - Day 12"""

from collections import deque
from math import isqrt

DIRS = L, R, U, D = -1, 1, -1000, 1000


def collapse(
    room: dict[int, str],
    steps: dict[str, dict[int, dict[int, int]]],
    doors: dict[int, tuple[int, int]],
    direction: int,
):
    """Collapses the rooms"""
    dist: dict[tuple[int, int], int] = {}
    queue = deque([(doors[direction], 0)])

    while queue:
        u, cost = queue.popleft()
        if u in dist and cost >= dist[u]:
            continue
        p, d, dist[u] = *u, cost
        if p + d in room:
            queue.append(((p + d, -d), cost + 1))
        for e, c in steps[room[p]][d].items():
            queue.append(((p, e), cost + c))

    return {e: dist[u] for e, u in doors.items() if e != direction and u in dist}


def parse(lines: str):
    """parse part of the input"""
    return {
        c + r * 1000: x
        for r, l in enumerate(lines.splitlines())
        for c, x in enumerate(l)
        if x != "#"
    }


def main():
    """Solves Day 12"""
    with open(0, encoding="utf-8") as f:
        raw_rooms = f.read().split("\n\n\n")
    rec: dict[str, dict[int, str]] = {}
    mun: dict[str, dict[int, str]] = {}
    for raw_room in raw_rooms:
        a, b, c = raw_room.split("\n\n")
        rec[a[6]] = parse(b)
        mun[a[6]] = parse(c)
    size = isqrt(len(rec["T"]))

    doors = {d: (size // 2 * (R + D + d), d) for d in DIRS}
    steps = {".": {d: {e: 0 for e in DIRS} for d in DIRS}}

    for rooms in [mun] + [rec] * 9:
        steps = {
            name: {d: collapse(room, steps, doors, d) for d in DIRS}
            for name, room in rooms.items()
        }

    print(steps["T"][L][R])


main()
