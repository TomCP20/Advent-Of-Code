"""Advent of Code - 2026 - Day 4"""

from itertools import batched, zip_longest


def main():
    """Solves Part 1 and 2 of Day 4"""
    with open(0, encoding="utf-8") as f:
        barcodes = f.read().splitlines()

    print(sum(num_instructions(barcode) for barcode in barcodes))
    print(num_instructions("".join(barcodes)))


def num_instructions(barcode: str):
    """Find the number of instructions required to print the barcode."""
    for i in range(1, len(barcode) + 1):
        sets = [
            set(chars) for chars in zip_longest(*batched(barcode, i), fillvalue="?")
        ]
        if all(("?" in s and len(s) == 2) or len(s) == 1 for s in sets):
            return i
    assert False


main()
