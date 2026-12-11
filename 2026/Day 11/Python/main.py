"""Advent of Code - 2026 - Day 11"""

import re


def part_1(instructions: list[str], acc: int = 2026):
    for instr in instructions:
        if m := re.fullmatch(r"acc = acc \+ (\-?\d+)", instr):
            acc += int(m.group(1))
        elif m := re.fullmatch(r"acc = (\-?\d+) - acc", instr):
            acc = int(m.group(1)) - acc
        elif m := re.fullmatch(r"acc = acc \+ (\-?\d+) if acc < (\-?\d+)", instr):
            if acc < int(m.group(2)):
                acc += int(m.group(1))
        elif m := re.fullmatch(r"acc = (\-?\d+) - acc if acc < (\-?\d+)", instr):
            if acc < int(m.group(2)):
                acc = int(m.group(1)) - acc
        elif m := re.fullmatch(r"acc = acc \+ (\-?\d+) if acc > (\-?\d+)", instr):
            if acc > int(m.group(2)):
                acc += int(m.group(1))
        elif m := re.fullmatch(r"acc = (\-?\d+) - acc if acc > (\-?\d+)", instr):
            if acc > int(m.group(2)):
                acc = int(m.group(1)) - acc
        else:
            assert False, instr
    return acc


def part_2(instructions: list[str]) -> int:

    ranges: list[tuple[int, int]] = [(2026, 2026)]

    for instr in instructions[::-1]:
        new_ranges: list[tuple[int, int]] = []
        for r_start, r_end in ranges:
            if m := re.fullmatch(r"acc = acc \+ (\-?\d+)", instr):
                x = int(m.group(1))
                start = r_start - x
                end = r_end - x
                new_ranges.append((start, end))
            elif m := re.fullmatch(r"acc = (\-?\d+) - acc", instr):
                x = int(m.group(1))
                start = x - r_end
                end = x - r_start
                new_ranges.append((start, end))
            elif m := re.fullmatch(r"acc = acc \+ (\-?\d+) if acc < (\-?\d+)", instr):
                x = int(m.group(1))
                y = int(m.group(2))
                start = r_start - x
                end = r_end - x
                new_ranges.append((max(r_start, y), r_end))
                new_ranges.append((start, min(end, y-1)))
            elif m := re.fullmatch(r"acc = (\-?\d+) - acc if acc < (\-?\d+)", instr):
                x = int(m.group(1))
                y = int(m.group(2))
                start = x - r_end
                end = x - r_start
                new_ranges.append((max(r_start, y), r_end))
                new_ranges.append((start, min(end, y-1)))
            elif m := re.fullmatch(r"acc = acc \+ (\-?\d+) if acc > (\-?\d+)", instr):
                x = int(m.group(1))
                y = int(m.group(2))
                start = r_start - x
                end = r_end - x
                new_ranges.append((r_start, min(r_end, y)))
                new_ranges.append((max(start, y + 1), end))
            elif m := re.fullmatch(r"acc = (\-?\d+) - acc if acc > (\-?\d+)", instr):
                x = int(m.group(1))
                y = int(m.group(2))
                start = x - r_end
                end = x - r_start
                new_ranges.append((r_start, min(r_end, y)))
                new_ranges.append((max(start, y + 1), end))
            else:
                assert False, instr
        ranges = compress(new_ranges)
    return sum(end-start+1 for start, end in ranges)


def compress(new_ranges: list[tuple[int, int]]):
    ranges: list[tuple[int, int]] = []
    new_ranges.sort()

    for r_start, r_end in new_ranges:
        if r_start > r_end:
            continue
        if ranges:
            l_start, l_end = ranges[-1]
            if r_start <= l_end+1:
                ranges[-1] = (l_start, max(l_end, r_end))
                continue
        ranges.append((r_start, r_end))
    return ranges



def main():
    """Solves Part 1 and 2 of Day 11"""
    with open(0, encoding="utf-8") as f:
        instructions = f.read().splitlines()
    print(part_1(instructions))

    print(part_2(instructions))


main()
