from argparse import ArgumentParser
from pathlib import Path

ILLEGIBLE = "?"


def works(barcode: list[str], k: int) -> bool:
    groups = {}
    for i, char in enumerate(barcode):
        groups.setdefault(i % k, "")
        groups[i % k] += char
    for group in groups.values():
        known_colors = {char for char in group if char != ILLEGIBLE}
        if len(known_colors) > 1:
            return False
    return True


def part1(data: str) -> int:
    barcodes = [list(line) for line in data.split("\n")]

    total_instructions = 0

    for barcode in barcodes:
        for k in range(1, len(barcode) + 1):
            if works(barcode, k):
                total_instructions += k
                break

    return total_instructions


def part2(data: str) -> int:
    giant_barcode = "".join(data.split("\n"))
    for k in range(1, len(giant_barcode) + 1):
        if works(list(giant_barcode), k):
            return k
    return -1


def main() -> None:
    parser = ArgumentParser()
    parser.add_argument("input", type=Path)

    args = parser.parse_args()

    data = args.input.read_text().strip()

    print("Part 1: ", part1(data))
    print("Part 2: ", part2(data))


if __name__ == "__main__":
    main()
