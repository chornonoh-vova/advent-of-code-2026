import sys
from argparse import ArgumentParser
from pathlib import Path

sys.setrecursionlimit(100000)

OBSTRUCTION = "#"
DAMAGED = "."

SHAPES = ["|", "-", "F", "7", "L", "J"]

CONNECTS = {
    SHAPES[0]: 0b0101,
    SHAPES[1]: 0b1010,
    SHAPES[2]: 0b0110,
    SHAPES[3]: 0b1100,
    SHAPES[4]: 0b0011,
    SHAPES[5]: 0b1001,
}

PRINT_TIME = {SHAPES[0]: 2, SHAPES[1]: 3, SHAPES[2]: 5, SHAPES[3]: 7, SHAPES[4]: 11, SHAPES[5]: 13}

DIRECTIONS = [(-1, 0), (0, 1), (1, 0), (0, -1)]


def total_print_time(grid: list[list[str]]) -> int:
    total = 0

    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j] == OBSTRUCTION or grid[i][j] == DAMAGED:
                continue
            total += PRINT_TIME[grid[i][j]] * (1 + i + j * 1000)

    return total


def print_grid(grid: list[list[str]]) -> None:
    for i in range(len(grid)):
        print("".join(grid[i]))


def is_ith_bit_set(num: int, i: int) -> bool:
    return num & (1 << i) != 0


def set_ith_bit(num: int, i: int) -> int:
    return num | (1 << i)


def opposite(direction: int) -> int:
    return (direction + 2) % 4


def connects_towards(shape: str, direction: int) -> bool:
    return shape in CONNECTS and is_ith_bit_set(CONNECTS[shape], direction)


def can_place(grid: list[list[str]], i: int, j: int, shape: str) -> bool:
    possible_mask = required_mask = 0

    for direction, (di, dj) in enumerate(DIRECTIONS):
        next_i, next_j = i + di, j + dj
        if not (0 <= next_i < len(grid) and 0 <= next_j < len(grid[0])):
            continue
        neighbor = grid[next_i][next_j]
        if neighbor == DAMAGED:
            possible_mask = set_ith_bit(possible_mask, direction)
        elif connects_towards(neighbor, opposite(direction)):
            required_mask = set_ith_bit(required_mask, direction)

    conn = CONNECTS[shape]

    mask = possible_mask | required_mask

    return conn & required_mask == required_mask and conn & ~mask == 0


def partially_fill(grid: list[list[str]]) -> None:
    n = len(grid)
    m = len(grid[0])

    while True:
        placed = 0
        for i in range(n):
            for j in range(m):
                if grid[i][j] == OBSTRUCTION:
                    continue
                elif grid[i][j] == DAMAGED:
                    possible_shapes = []
                    for shape in SHAPES:
                        if can_place(grid, i, j, shape):
                            possible_shapes.append(shape)

                    if len(possible_shapes) == 1:
                        grid[i][j] = possible_shapes[0]
                        placed += 1

        if placed == 0:
            break


def part1(data: str) -> int:
    grid = [list(line) for line in data.splitlines()]

    partially_fill(grid)

    print_grid(grid)

    return total_print_time(grid)


def closes_small_loop(grid: list[list[str]], r: int, c: int, total_cells: int) -> bool:
    shape = grid[r][c]
    d = next(k for k in range(4) if connects_towards(shape, k))
    i, j = r, c
    length = 0
    while True:
        i, j = i + DIRECTIONS[d][0], j + DIRECTIONS[d][1]
        length += 1
        if (i, j) == (r, c):
            return length != total_cells
        shape = grid[i][j]
        if shape == DAMAGED:
            return False
        came_from = opposite(d)
        d = next(k for k in range(4) if connects_towards(shape, k) and k != came_from)


def fully_fill(grid: list[list[str]]) -> None:
    n = len(grid)
    m = len(grid[0])

    total_cells = sum(char != OBSTRUCTION for row in grid for char in row)

    empty = []

    for i in range(n):
        for j in range(m):
            if grid[i][j] == DAMAGED:
                empty.append((i, j))

    def backtrack(idx: int) -> bool:
        if idx == len(empty):
            return True

        r, c = empty[idx]

        for shape in SHAPES:
            if not can_place(grid, r, c, shape):
                continue

            grid[r][c] = shape

            if closes_small_loop(grid, r, c, total_cells):
                grid[r][c] = DAMAGED
                continue

            if backtrack(idx + 1):
                return True

            grid[r][c] = DAMAGED

        return False

    backtrack(0)


def part2(data: str) -> int:
    grid = [list(line) for line in data.splitlines()]

    partially_fill(grid)

    fully_fill(grid)

    print_grid(grid)

    return total_print_time(grid)


def main() -> None:
    parser = ArgumentParser()
    parser.add_argument("input", type=Path)

    args = parser.parse_args()

    data = args.input.read_text().strip()

    print("Part 1:", part1(data))
    print("Part 2:", part2(data))


if __name__ == "__main__":
    main()
