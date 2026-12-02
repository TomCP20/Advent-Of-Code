"""Advent of Code - 2026 - Day 2"""



from collections import Counter
from functools import reduce


def calculate_distance(program: str):
    """Calculates the distance the robot would travel given a certain program."""
    return reduce(lambda pos, instr: pos + ("roygbv".index(instr) - pos - 1) % 6 + 1, program, 0)

def main():
    """Solves Part 1 and 2 of Day 2"""
    with open(0, encoding="utf-8") as f:
        program = f.read()
    print(calculate_distance(program))
    c = Counter(program)
    new_program = "r"*c["r"] + "v"*c["v"] + "b"*c["b"] + "g"*c["g"] + "y"*c["y"] + "o"*c["o"]
    print(calculate_distance(new_program))




main()
