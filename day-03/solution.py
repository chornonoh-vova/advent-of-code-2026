from argparse import ArgumentParser
from pathlib import Path

TREE = "#"


def part1(data: str) -> int:
    area_map = [list(line) for line in data.split("\n")]

    n = len(area_map)
    m = len(area_map[0])

    squares = 0

    for i in range(n):
        for j in range(m):
            for d in range(m - j):
                if d == 0:
                    continue
                coords = [
                    (i, j),
                    (i, j + d),
                    (i + d, j),
                    (i + d, j + d),
                ]

                trees_cnt = 0
                for r, c in coords:
                    if r >= n or c >= m:
                        break
                    if area_map[r][c] == TREE:
                        trees_cnt += 1

                if trees_cnt == 4:
                    squares += 1

    return squares


def part2(data: str) -> int:
    area_map = [list(line) for line in data.split("\n")]

    n = len(area_map)
    m = len(area_map[0])

    squares = 0

    for i in range(n):
        for j in range(m):
            if area_map[i][j] != TREE:
                continue

            for d in range(1, min(n, m)):
                for r in range(d):
                    coords = [
                        (i, j),
                        (i + r, j + d - r),
                        (i + d - r, j - r),
                        (i + d, j + d - 2 * r),
                    ]

                    tree_cnt = 0
                    for x, y in coords:
                        if x >= n or x < 0 or y >= m or y < 0 or area_map[x][y] != TREE:
                            break
                        tree_cnt += 1

                    if tree_cnt == 4:
                        squares += 1

    return squares


def main() -> None:
    parser = ArgumentParser()
    parser.add_argument("input", type=Path)

    args = parser.parse_args()

    data = args.input.read_text().strip()

    print("Part 1: ", part1(data))
    print("Part 2: ", part2(data))


if __name__ == "__main__":
    main()
