"""Advent of Code - 2026 - Day 8"""

import numpy as np

type Instructions = list[tuple[str, int, int] | tuple[str, int, int, str] | tuple[str, str, str]]


def main():
    """Solves Part 1 and 2 of Day 8"""
    with open(0, encoding="utf-8") as f:
        lines = f.read().splitlines()

    instructions: Instructions = []
    labels: set[str] = set()

    for line in lines:
        match line.split():
            case label1, _, _, p:
                x, y = p.split(",")
                instructions.append((label1, int(x), int(y)))
                labels.add(label1)
            case label1, _, p, _, label2:
                x, y = p.split(",")
                instructions.append((label1, int(x), int(y), label2))
                labels.add(label1)
                labels.add(label2)
            case label1, _, _, label2, _, label3:
                instructions.append((label1, label2, label3))
                labels.add(label1)
                labels.add(label2)
                labels.add(label3)
            case _:
                assert False

    label_index = {label: i for i, label in enumerate(labels)}

    matrix_a: list[list[int]] = []
    matrix_b: list[tuple[int, int]] = []

    for instruction in instructions:
        row = [0] * len(labels)
        match instruction:
            case (str() as label1, int() as x, int() as y):
                # label1_x = x
                row[label_index[label1]] = 1
                matrix_b.append((x, y))
            case (str() as label1, int() as dx, int() as dy, str() as label2):
                # label1_x - label2_x = dx
                row[label_index[label1]] = 1
                row[label_index[label2]] = -1
                matrix_b.append((dx, dy))
            case (str() as label1, str() as label2, str() as label3):
                # 2*label1_x - label2_x - lebel3_x = 0
                row[label_index[label1]] = 2
                row[label_index[label2]] = -1
                row[label_index[label3]] = -1
                matrix_b.append((0, 0))
        matrix_a.append(row)
    matrix_x = np.linalg.lstsq(matrix_a, matrix_b)[0].round()
    p1 = matrix_x[label_index["SHOVEL"]]
    p2 = matrix_x[label_index["X"]]
    print(f"{int(p1[0])},{int(p1[1])}")
    print(f"{int(p2[0])},{int(p2[1])}")


main()
