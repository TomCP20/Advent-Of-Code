"""Advent of Code - 2026 - Day 8"""

import re


def get_location(
    labels: dict[str, tuple[int, int] | tuple[int, int, str] | tuple[str, str]],
    loc_label: str,
) -> tuple[int, int]:
    """Get the location of the given label"""
    match labels[loc_label]:
        case (int() as x, int() as y):
            return (x, y)
        case (int() as dx, int() as dy, str() as label):
            ox, oy = get_location(labels, label)
            x, y = ox + dx, oy + dy
            labels[loc_label] = (x, y)
            return (x, y)
        case (str() as label1, str() as label2):
            x1, y1 = get_location(labels, label1)
            x2, y2 = get_location(labels, label2)
            x, y = (x1 + x2)//2, (y1 + y2)//2
            labels[loc_label] = (x, y)
            return (x, y)


def main():
    """Solves Part 1 and 2 of Day 8"""
    with open(0, encoding="utf-8") as f:
        instructions = f.read().splitlines()
    labels: dict[str, tuple[int, int] | tuple[int, int, str] | tuple[str, str]] = {}
    for instr in instructions:
        m = re.fullmatch(r"(\w+) is at (\d+),(\d+)", instr)
        if m:
            label, x, y = m.groups()
            labels[label] = (int(x), int(y))
            continue
        m = re.fullmatch(r"(\w+) is ([+-]\d+),([+-]\d+) from (\w+)", instr)
        if m:
            label1, x, y, label2 = m.groups()
            labels[label1] = (int(x), int(y), label2)
            continue
        m = re.fullmatch(r"(\w+) is between (\w+) and (\w+)", instr)
        if m:
            label1, label2, label3 = m.groups()
            labels[label1] = (label2, label3)
            continue
        assert False
    location = get_location(labels, "SHOVEL")
    print(f"{location[0]},{location[1]}")


main()
