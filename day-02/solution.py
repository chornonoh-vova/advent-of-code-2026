from argparse import ArgumentParser
from collections import Counter
from pathlib import Path

colors = "roygbv"


def part1(program: str) -> None:
    total_travel = 0
    position = 0
    for index, color in enumerate(program):
        destination = colors.index(color)
        if destination > position:
            total_travel += destination - position
        else:
            total_travel += len(colors) - position + destination
        position = destination
    print(total_travel)


def part2(program: str) -> None:
    program_counts = Counter(program)
    total_travel = 0
    position = 0
    for _ in range(len(program)):
        max_color = ""
        max_destination = -1
        max_distance = 0
        for color, count in program_counts.items():
            if count == 0:
                continue

            distance = 0
            destination = colors.index(color)
            if destination > position:
                distance = destination - position
            else:
                distance = len(colors) - position + destination

            if distance > max_distance:
                max_color = color
                max_destination = destination
                max_distance = distance

        program_counts[max_color] -= 1

        total_travel += max_distance
        position = max_destination
    print(total_travel)


def main() -> None:
    parser = ArgumentParser()
    parser.add_argument("input", type=Path)

    args = parser.parse_args()

    data = args.input.read_text().strip()

    print("Part 1:")
    part1(data)

    print("Part 2:")
    part2(data)


if __name__ == "__main__":
    main()
