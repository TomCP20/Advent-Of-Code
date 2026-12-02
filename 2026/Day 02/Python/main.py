"""Advent of Code - 2026 - Day 2"""

def calculate_distance(program: str):
    """Calculates the distance the robot would travel given a certain program."""
    pos = 0
    for instruction in program:
        pos += ("roygbv".index(instruction) - pos - 1) % 6 + 1
    return pos

def main():
    """Solves Part 1 and 2 of Day 2"""
    with open(0, encoding="utf-8") as f:
        program = f.read()
    print(calculate_distance(program))
    new_program = "r"*program.count("r") + "v"*program.count("v") + "b"*program.count("b") + "g"*program.count("g") + "y"*program.count("y") + "o"*program.count("o")
    print(calculate_distance(new_program))




main()
