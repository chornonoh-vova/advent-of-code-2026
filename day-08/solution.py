from argparse import ArgumentParser
from pathlib import Path


def part1(data: str) -> str:
    parameters = data.splitlines()

    seed = parameters[0].split(": ")[1]
    password_start = int(parameters[1].split(": ")[1])
    password_length = int(parameters[2].split(": ")[1])

    n = 1

    while len(seed) < password_start + password_length:
        seed += seed[n - 1 : n + n - 1][::-1]
        n += 1

    return seed[password_start - 1 : password_start + password_length - 1]


def step_end(step: int, seed_length: int) -> int:
    letters_added = step * (step + 1) // 2
    return seed_length + letters_added


def find_step(position: int, seed_length: int) -> int:
    low = 1
    high = position

    while low < high:
        middle = (low + high) // 2
        if step_end(middle, seed_length) >= position:
            high = middle
        else:
            low = middle + 1

    return low


def char_at(position: int, seed: str) -> str:
    seed_length = len(seed)

    while position > seed_length:
        step = find_step(position, seed_length)
        start = step_end(step - 1, seed_length) + 1
        offset = position - start
        position = (2 * step - 1) - offset

    return seed[position - 1]


def part2(data: str) -> str:
    parameters = data.splitlines()

    seed = parameters[0].split(": ")[1]
    password_start = int(parameters[1].split(": ")[1]) + 100000000000000
    password_length = int(parameters[2].split(": ")[1])

    password = ""

    for p in range(password_start, password_start + password_length):
        password += char_at(p, seed)

    return password


def main() -> None:
    parser = ArgumentParser()
    parser.add_argument("input", type=Path)

    args = parser.parse_args()

    data = args.input.read_text().strip()

    print("Part 1:", part1(data))
    print("Part 2:", part2(data))


if __name__ == "__main__":
    main()
