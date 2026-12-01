import argparse
from collections import Counter
from functools import reduce
from pathlib import Path


def parse(data: str) -> list[int]:
    return list(map(int, data.split("\n")))


def part1(data: str) -> None:
    ids = parse(data)
    frequency = Counter(ids)
    most_common = frequency.most_common(3)
    result = reduce(lambda acc, val: acc * val[0], most_common, 1)
    print(result)


def part2(data: str) -> None:
    ids = parse(data)
    frequency = Counter(ids)
    least_common = frequency.most_common()[:-4:-1]
    result = reduce(lambda acc, val: acc * val[0], least_common, 1)
    print(result)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    args = parser.parse_args()

    data = args.input.read_text().strip()
    print("Part 1:")
    part1(data)

    print("Part 2:")
    part2(data)


if __name__ == "__main__":
    main()
