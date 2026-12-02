"""Advent of Code - 2026 - Day 2"""



from functools import reduce


def find_distance(program: str):
    """Calculates the distance the robot would travel given a certain program."""
    return reduce(lambda pos, instr: pos + ("roygbv".index(instr) - pos - 1) % 6 + 1, program, 0)

def main():
    """Solves Part 1 and 2 of Day 2"""
    with open(0, encoding="utf-8") as f:
        program = f.read()
    print(find_distance(program))
    print(find_distance("".join(sorted(program, key="rvbgyo".index))))




main()
