"""Advent of Code - 2026 - Day 11"""

import re


def main():
    """Solves Part 1 and 2 of Day 11"""
    with open(0, encoding="utf-8") as f:
        instructions = f.read().splitlines()
    acc = 2026
    for instruction in instructions:
        if m := re.fullmatch(r"acc = acc \+ (\-?\d+)", instruction):
            acc += int(m.group(1))
        elif m := re.fullmatch(r"acc = (\-?\d+) - acc", instruction):
            acc = int(m.group(1)) - acc
        elif m := re.fullmatch(r"acc = acc \+ (\-?\d+) if acc < (\-?\d+)", instruction):
            if acc < int(m.group(2)):
                acc += int(m.group(1))
        elif m := re.fullmatch(r"acc = (\-?\d+) - acc if acc < (\-?\d+)", instruction):
            if acc < int(m.group(2)):
                acc = int(m.group(1)) - acc
        elif m := re.fullmatch(r"acc = acc \+ (\-?\d+) if acc > (\-?\d+)", instruction):
            if acc > int(m.group(2)):
                acc += int(m.group(1))
        elif m := re.fullmatch(r"acc = (\-?\d+) - acc if acc > (\-?\d+)", instruction):
            if acc > int(m.group(2)):
                acc = int(m.group(1)) - acc
        else:
            assert False, instruction
    print(acc)

main()
