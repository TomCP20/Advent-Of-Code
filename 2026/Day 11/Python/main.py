"""Advent of Code - 2026 - Day 11"""


def part_1(instructions: list[str]):
    """Solves Part 1 of Day 11"""
    acc = 2026
    for instr in instructions:
        match instr.split():
            case _, _, _, "+", x:
                acc += int(x)
            case _, _, x, "-", _:
                acc = int(x) - acc
            case _, _, _, "+", x, _, _, "<", y:
                if acc < int(y):
                    acc += int(x)
            case _, _, x, "-", _, _, _, "<", y:
                if acc < int(y):
                    acc = int(x) - acc
            case _, _, _, "+", x, _, _, ">", y:
                if acc > int(y):
                    acc += int(x)
            case _, _, x, "-", _, _, _, ">", y:
                if acc > int(y):
                    acc = int(x) - acc
            case _:
                assert False, instr
    return acc


def part_2(instructions: list[str]) -> int:
    """Solves Part 2 of Day 11"""
    ranges: list[tuple[int, int]] = [(2026, 2026)]
    for instr in instructions[::-1]:
        new_ranges: list[tuple[int, int]] = []
        match instr.split():
            case _, _, _, "+", x:
                for r_start, r_end in ranges:
                    start = r_start - int(x)
                    end = r_end - int(x)
                    new_ranges.append((start, end))
            case _, _, x, "-", _:
                for r_start, r_end in ranges:
                    start = int(x) - r_end
                    end = int(x) - r_start
                    new_ranges.append((start, end))
            case _, _, _, "+", x, _, _, "<", y:
                for r_start, r_end in ranges:
                    start = r_start - int(x)
                    end = r_end - int(x)
                    new_ranges.append((max(r_start, int(y)), r_end))
                    new_ranges.append((start, min(end, int(y) - 1)))
            case _, _, x, "-", _, _, _, "<", y:
                for r_start, r_end in ranges:
                    start = int(x) - r_end
                    end = int(x) - r_start
                    new_ranges.append((max(r_start, int(y)), r_end))
                    new_ranges.append((start, min(end, int(y) - 1)))
            case _, _, _, "+", x, _, _, ">", y:
                for r_start, r_end in ranges:
                    start = r_start - int(x)
                    end = r_end - int(x)
                    new_ranges.append((r_start, min(r_end, int(y))))
                    new_ranges.append((max(start, int(y) + 1), end))
            case _, _, x, "-", _, _, _, ">", y:
                for r_start, r_end in ranges:
                    start = int(x) - r_end
                    end = int(x) - r_start
                    new_ranges.append((r_start, min(r_end, int(y))))
                    new_ranges.append((max(start, int(y) + 1), end))
            case _:
                assert False, instr
        ranges = compress(new_ranges)
    return sum(end - start + 1 for start, end in ranges)


def compress(new_ranges: list[tuple[int, int]]):
    """Merge a list of ranges"""
    ranges: list[tuple[int, int]] = []
    new_ranges.sort()
    for r_start, r_end in new_ranges:
        if r_start > r_end:
            continue
        if ranges:
            l_start, l_end = ranges[-1]
            if r_start <= l_end + 1:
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
