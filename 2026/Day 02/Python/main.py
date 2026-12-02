"""Advent of Code - 2026 - Day 2"""


def main():
    """Solves Part 1 and 2 of Day 2"""
    with open(0, encoding="utf-8") as f:
        program = f.read()
    waypoints = "roygbv"
    pos = 0
    for instruction in program:
        pos += (waypoints.index(instruction) - pos - 1) % 6 + 1
    print(pos)


main()
