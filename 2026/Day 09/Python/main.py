"""Advent of Code - 2026 - Day 9"""

from enum import Enum


class Dir(Enum):
    UP = (0, -1)
    DOWN = (0, 1)
    LEFT = (-1, 0)
    RIGHT = (1, 0)


def display(mainboard: list[list[str]]):
    for row in mainboard:
        print("".join(row))
    print()


def get_trace(a: Dir, b: Dir):
    match (a, b):
        case (Dir.UP, Dir.DOWN) | (Dir.DOWN, Dir.UP):
            return "|"
        case (Dir.LEFT, Dir.RIGHT) | (Dir.RIGHT, Dir.LEFT):
            return "-"
        case (Dir.DOWN, Dir.RIGHT) | (Dir.RIGHT, Dir.DOWN):
            return "F"
        case (Dir.DOWN, Dir.LEFT) | (Dir.LEFT, Dir.DOWN):
            return "7"
        case (Dir.UP, Dir.RIGHT) | (Dir.RIGHT, Dir.UP):
            return "L"
        case (Dir.UP, Dir.LEFT) | (Dir.LEFT, Dir.UP):
            return "J"
        case (_, _):
            assert False, (a, b)


def main():
    """Solves Part 1 and 2 of Day 9"""
    with open(0, encoding="utf-8") as f:
        mainboard = list(map(list, f.read().splitlines()))
    h = len(mainboard)
    w = len(mainboard[0])
    display(mainboard)

    changed = True
    while changed:
        changed = False
        for y in range(h):
            for x in range(w):
                if mainboard[y][x] != ".":
                    continue
                all_traces: set[Dir] = set()
                intact_traces: set[Dir] = set()
                for d in Dir:
                    dx, dy = d.value
                    nx, ny = x + dx, y + dy
                    if not (0 <= nx < w and 0 <= ny < h):
                        continue
                    match (d, mainboard[ny][nx]):
                        case (_, "."):
                            all_traces.add(d)
                        case (_, "#"):
                            continue
                        case (
                            (Dir.UP, "|" | "F" | "7")
                            | (Dir.DOWN, "|" | "L" | "J")
                            | (Dir.LEFT, "-" | "F" | "L")
                            | (Dir.RIGHT, "-" | "7" | "J")
                        ):
                            intact_traces.add(d)
                            all_traces.add(d)
                        case (_, _):
                            continue
                if len(intact_traces) == 2:
                    a, b, *_ = intact_traces
                elif len(all_traces) == 2:
                    a, b, *_ = all_traces
                else:
                    continue
                mainboard[y][x] = get_trace(a, b)
                changed = True

    display(mainboard)
    time = 0
    for y, row in enumerate(mainboard):
        for x, trace in enumerate(row):
            match trace:
                case "|":
                    time += 2 * (1000 * x + y + 1)
                case "-":
                    time += 3 * (1000 * x + y + 1)
                case "F":
                    time += 5 * (1000 * x + y + 1)
                case "7":
                    time += 7 * (1000 * x + y + 1)
                case "L":
                    time += 11 * (1000 * x + y + 1)
                case "J":
                    time += 13 * (1000 * x + y + 1)
                case _:
                    continue
    print(time)


main()
