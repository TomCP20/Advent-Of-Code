"""Advent of Code - 2026 - Day 7"""


from itertools import chain
import numpy as np


def parse_line(line: str):
    """parse a line of input"""
    match line.split():
        case label1, _, _, p:
            x, y = p.split(",")
            return (label1, int(x), int(y))
        case label1, _, p, _, label2:
            x, y = p.split(",")
            return (label1, int(x), int(y), label2)
        case label1, _, _, label2, _, label3:
            return (label1, label2, label3)
        case _:
            assert False


def main():
    """Solves Part 1 and 2 of Day 7"""
    with open(0, encoding="utf-8") as f:
        instructions = list(map(parse_line, f.read().splitlines()))

    labels = {label for label in chain(*instructions) if isinstance(label, str)}
    label_index = {label: i for i, label in enumerate(labels)}

    matrix_a, matrix_b = build_matrices(instructions, label_index)
    matrix_x = np.linalg.lstsq(matrix_a, matrix_b)[0].round()
    for goal in ["SHOVEL", "X"]:
        p = matrix_x[label_index[goal]]
        print(f"{int(p[0])},{int(p[1])}")


def build_matrices(
    instructions: list[
        tuple[str, int, int] | tuple[str, int, int, str] | tuple[str, str, str]
    ],
    label_index: dict[str, int],
):
    """convert instructions into 2 matrices representing a seris of linear equations"""
    matrix_a: list[list[int]] = []
    matrix_b: list[tuple[int, int]] = []

    for instruction in instructions:
        row = [0] * len(label_index)
        match instruction:
            case (str() as label1, int() as x, int() as y):
                row[label_index[label1]] = 1
                matrix_b.append((x, y))
            case (str() as label1, int() as dx, int() as dy, str() as label2):
                row[label_index[label1]] = 1
                row[label_index[label2]] = -1
                matrix_b.append((dx, dy))
            case (str() as label1, str() as label2, str() as label3):
                row[label_index[label1]] = 2
                row[label_index[label2]] = -1
                row[label_index[label3]] = -1
                matrix_b.append((0, 0))
        matrix_a.append(row)
    return matrix_a, matrix_b


main()