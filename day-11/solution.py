from argparse import ArgumentParser
from collections.abc import Callable
from pathlib import Path

Range = tuple[int, int]


class Instruction:
    type: str
    x: int
    y: int
    op: str | None
    cond: Callable[[int], bool] | None

    def __init__(self, instruction: str) -> None:
        _, instr = instruction.split(" = ")
        instr = instr.split(" if ")

        if instr[0].startswith("acc + "):
            self.type = "add"
            self.x = int(instr[0][5:])
        elif instr[0].endswith(" - acc"):
            self.type = "sub"
            self.x = int(instr[0][:-5])

        self.cond = None
        self.op = None

        if len(instr) == 2:
            cond = instr[1]
            if cond.startswith("acc < "):
                self.op = "<"
                self.y = int(cond[5:])
                self.cond = lambda acc: acc < self.y
            elif cond.startswith("acc > "):
                self.op = ">"
                self.y = int(cond[5:])
                self.cond = lambda acc: acc > self.y

    def apply(self, acc: int) -> int:
        if self.cond is not None and not self.cond(acc):
            return acc

        if self.type == "add":
            return acc + self.x
        elif self.type == "sub":
            return self.x - acc

        raise ValueError("Unknown instruction type")

    def split(self, r: Range) -> tuple[Range | None, Range | None]:
        lo, hi = r

        if self.op == "<":
            true_part = (lo, min(hi, self.y - 1))
            false_part = (max(lo, self.y), hi)
        elif self.op == ">":
            true_part = (max(lo, self.y + 1), hi)
            false_part = (lo, min(hi, self.y))
        else:
            raise ValueError("Unknown comparison operator")

        return (
            true_part if true_part[0] <= true_part[1] else None,
            false_part if false_part[0] <= false_part[1] else None,
        )

    def reverse(self, out: Range) -> list[Range]:
        acc = []
        lo, hi = out

        inverse = out
        if self.type == "add":
            inverse = (lo - self.x, hi - self.x)
        elif self.type == "sub":
            inverse = (self.x - hi, self.x - lo)
        else:
            raise ValueError("Unknown instruction type")

        if self.op is None:
            acc.append(inverse)
        else:
            _, false_part = self.split(out)
            if false_part is not None:
                acc.append(false_part)

            true_part, _ = self.split(inverse)
            if true_part is not None:
                acc.append(true_part)

        return acc


def part1(data: str) -> int:
    instructions = [Instruction(line) for line in data.splitlines()]

    acc = 2026

    for instruction in instructions:
        acc = instruction.apply(acc)

    return acc


def merge(ranges: list[Range]) -> list[Range]:
    merged = []
    sorted_ranges = sorted(ranges)

    for lo, hi in sorted_ranges:
        if len(merged) > 0 and lo <= merged[-1][1] + 1:
            merged[-1] = (merged[-1][0], max(hi, merged[-1][1]))
        else:
            merged.append((lo, hi))

    return merged


def part2(data: str) -> int:
    instructions = [Instruction(line) for line in data.splitlines()]

    possible: list[Range] = [(2026, 2026)]

    for instruction in reversed(instructions):
        next_acc = []
        for out in possible:
            next_acc.extend(instruction.reverse(out))
        possible = merge(next_acc)

    return sum(hi - lo + 1 for lo, hi in possible)


def main() -> None:
    parser = ArgumentParser()
    parser.add_argument("input", type=Path)

    args = parser.parse_args()

    data = args.input.read_text().strip()

    print("Part 1:", part1(data))
    print("Part 2:", part2(data))


if __name__ == "__main__":
    main()
