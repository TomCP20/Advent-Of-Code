"""Advent of Code - 2026 - Day 9"""

from enum import Enum


class Dir(Enum):
    """An Enum representing the 4 cardinal directions"""

    UP = (0, -1)
    DOWN = (0, 1)
    LEFT = (-1, 0)
    RIGHT = (1, 0)


def add_dir(x: int, y: int, d: Dir):
    """Add a direction to a position"""
    dx, dy = d.value
    return x + dx, y + dy


def display(mainboard: list[list[str]]):
    """Print out the mainboard to std out"""
    print()
    for row in mainboard:
        print("".join(row))
    print()


def print_time(mainboard: list[list[str]]):
    """Calculate The print time of the mainboard"""
    trace_time = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
    return sum(
        trace_time.get(trace, 0) * (1000 * x + y + 1)
        for y, row in enumerate(mainboard)
        for x, trace in enumerate(row)
    )


def get_trace_type(a: Dir, b: Dir):
    """Find the trace type that connects in the directions a and b"""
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
    """Find all traces that could connect to the trace at x, y"""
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
    """Follow the path of traces starting from x, y"""
    x, y = add_dir(x, y, d)
    while mainboard[y][x] != ".":
        match (d, mainboard[y][x]):
            case (Dir.UP, "|") | (Dir.LEFT, "L") | (Dir.RIGHT, "J"):
                d = Dir.UP
            case (Dir.DOWN, "|") | (Dir.LEFT, "F") | (Dir.RIGHT, "7"):
                d = Dir.DOWN
            case (Dir.UP, "7") | (Dir.DOWN, "J") | (Dir.LEFT, "-"):
                d = Dir.LEFT
            case (Dir.UP, "F") | (Dir.DOWN, "L") | (Dir.RIGHT, "-"):
                d = Dir.RIGHT
            case (_, _):
                assert False, (d, mainboard[y][x])
        x, y = add_dir(x, y, d)
    return x, y


def repair_board(mainboard: list[list[str]], part2: bool = False):
    """Repair the mainboard"""
    changed = True
    while changed:
        changed = False
        for y, row in enumerate(mainboard):
            for x, trace in enumerate(row):
                if trace != ".":
                    continue
                traces, intact_traces = find_traces(mainboard, x, y)
                if len(intact_traces) == 2:
                    traces = intact_traces
                elif part2 and len(intact_traces) == 1 and len(traces) > 2:
                    path_end = follw_traces(mainboard, x, y, intact_traces.pop())
                    if any(add_dir(x, y, (witness := d)) == path_end for d in Dir):
                        traces.remove(witness)

                if len(traces) == 2:
                    a, b, *_ = traces
                    mainboard[y][x] = get_trace_type(a, b)
                    changed = True


def main():
    """Solves Part 1 and 2 of Day 9"""
    with open(0, encoding="utf-8") as f:
        mainboard = list(map(list, f.read().splitlines()))
    repair_board(mainboard)
    print(print_time(mainboard))
    repair_board(mainboard, True)
    print(print_time(mainboard))


main()
