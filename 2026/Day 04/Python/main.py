"""Advent of Code - 2026 - Day 4"""

def main():
    """Solves Part 1 and 2 of Day 4"""
    with open(0, encoding="utf-8") as f:
        barcodes = f.read().splitlines()
    print(sum(map(num_instructions, barcodes)))
    print(num_instructions("".join(barcodes)))


def num_instructions(barcode: str):
    """Find the number of instructions required to print the barcode."""
    for i in range(1, len(barcode)):
        sets = (set(barcode[j::i]) for j in range(i))
        if all(len(s) == 1 or len(s) == 2 and "?" in s for s in sets):
            return i
    return len(barcode)


main()
