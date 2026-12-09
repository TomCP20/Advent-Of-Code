"""Advent of Code - 2026 - Day 9"""

from enum import Enum


class Dir(Enum):
    UP = (0, -1)
    DOWN = (0, 1)
    LEFT = (-1, 0)
    RIGHT = (1, 0)

def add_dir(x:int, y:int, dir: Dir):
    dx, dy = dir.value
    return x + dx, y + dy


def display(mainboard: list[list[str]]):
    print()
    for row in mainboard:
        print("".join(row))
    print()


def print_time(mainboard: list[list[str]]):
    trace_time = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
    return sum(
        trace_time.get(trace, 0) * (1000 * x + y + 1)
        for y, row in enumerate(mainboard)
        for x, trace in enumerate(row)
    )


def get_trace_type(a: Dir, b: Dir):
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


def find_traces(mainboard: list[list[str]], x: int, y: int):
    all_traces: set[Dir] = set()
    intact_traces: set[Dir] = set()
    for d in Dir:
        nx, ny = add_dir(x, y, d)
        if not (0 <= nx < len(mainboard[0]) and 0 <= ny < len(mainboard)):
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
    return all_traces, intact_traces

def follw_traces(mainboard: list[list[str]], x: int, y: int, d: Dir):
    while mainboard[y][x] != ".":
        match (d, mainboard[y][x]):
            case (Dir.UP, "|"):
                d = Dir.UP
            case (Dir.UP, "F"):
                d = Dir.RIGHT
            case (Dir.UP, "7"):
                d = Dir.LEFT

            case (Dir.DOWN, "|"):
                d = Dir.DOWN
            case (Dir.DOWN, "L"):
                d = Dir.RIGHT
            case (Dir.DOWN, "J"):
                d = Dir.LEFT

            case (Dir.LEFT, "-"):
                d = Dir.LEFT
            case (Dir.LEFT, "F"):
                d = Dir.DOWN
            case (Dir.LEFT, "L"):
                d = Dir.UP

            case (Dir.RIGHT, "-"):
                d = Dir.RIGHT
            case (Dir.RIGHT, "7"):
                d = Dir.DOWN
            case (Dir.RIGHT, "J"):
                d = Dir.UP

            case (_, _):
                assert False, (d, mainboard[y][x])
        x, y = add_dir(x, y, d)
    return x, y



def repair_board(mainboard: list[list[str]], part2: bool = False):
    changed = True
    while changed:
        changed = False
        for y, row in enumerate(mainboard):
            for x, trace in enumerate(row):
                if trace != ".":
                    continue
                all_traces, intact_traces = find_traces(mainboard, x, y)
                if len(intact_traces) == 2:
                    a, b, *_ = intact_traces
                    mainboard[y][x] = get_trace_type(a, b)
                    changed = True
                elif len(all_traces) == 2:
                    a, b, *_ = all_traces
                    mainboard[y][x] = get_trace_type(a, b)
                    changed = True
                elif part2 and len(intact_traces) == 1 and len(all_traces) > 2:
                    intact_trace_dir = intact_traces.pop()
                    intact_trace_pos = add_dir(x, y, intact_trace_dir)
                    path_end = follw_traces(mainboard, intact_trace_pos[0], intact_trace_pos[1], intact_trace_dir)
                    for d in Dir:
                        adj = add_dir(x, y, d)
                        if adj == path_end:
                            all_traces.remove(d)
                            if len(all_traces) == 2:
                                a, b, *_ = all_traces
                                mainboard[y][x] = get_trace_type(a, b)
                                changed = True
                                break


def main():
    """Solves Part 1 and 2 of Day 9"""
    with open(0, encoding="utf-8") as f:
        mainboard = list(map(list, f.read().splitlines()))
    repair_board(mainboard)
    print(print_time(mainboard))
    repair_board(mainboard, True)
    print(print_time(mainboard))

    #print(follw_traces(mainboard, 0, 1, Dir.LEFT))


main()
