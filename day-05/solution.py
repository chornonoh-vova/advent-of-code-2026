import re
from argparse import ArgumentParser
from pathlib import Path

MAX_DISPLAY = 4


class Button:
    button_label: str
    op: str
    a: int
    b: int

    def __init__(self, button_label: str):
        self.button_label = button_label

        if re.match(r"\[\d\]", self.button_label):
            self.op = "append"
            self.a = int(self.button_label[1:-1])
        elif re.match(r"\[\*\d\]", self.button_label):
            self.op = "mult"
            self.a = int(self.button_label[2:-1])
        elif re.match(r"\[/\d\]", self.button_label):
            self.op = "div"
            self.a = int(self.button_label[2:-1])
        elif re.match(r"\[\d->\d\]", self.button_label):
            self.op = "replace"
            self.a = int(self.button_label[1:-1].split("->")[0])
            self.b = int(self.button_label[1:-1].split("->")[1])
        elif self.button_label == "[oct]":
            self.op = "oct"
        elif self.button_label == "[bksp]":
            self.op = "bksp"
        else:
            raise ValueError("Unknown button label: " + self.button_label)

    def apply(self, n: int) -> int:
        next = ""
        if self.op == "append":
            if n == 0:
                return self.a
            next = str(n) + str(self.a)
        elif self.op == "mult":
            next = str(n * self.a)
        elif self.op == "div":
            next = str(n // self.a)
        elif self.op == "replace":
            next = str(n).replace(str(self.a), str(self.b))
        elif self.op == "oct":
            next = format(n, "o")
        else:
            n_str = str(n)
            if len(n_str) == 1:
                return 0
            return int(n_str[:-1])

        if len(next) > MAX_DISPLAY:
            return n
        return int(next)

    def __repr__(self) -> str:
        return f"Button({self.button_label})"


def part1(data: str) -> int:
    buttons = [Button(button_label) for button_label in data.split(" ")]
    nums = set()

    max_depth = 3

    def generate(curr: int, depth: int) -> None:
        if depth > max_depth:
            return

        nums.add(curr)

        for button in buttons:
            generate(button.apply(curr), depth + 1)

    generate(0, 0)

    return sum(nums)


def part2(data: str) -> int:
    buttons = [Button(button_label) for button_label in data.split(" ")]
    nums = {0}

    curr_nums = {0}
    curr_depth = 0

    while True:
        next_nums = set()
        for curr in curr_nums:
            for button in buttons:
                next = button.apply(curr)
                if next not in nums:
                    nums.add(next)
                    next_nums.add(next)

        if len(next_nums) == 0:
            break

        curr_nums = next_nums
        curr_depth += 1

    return sum(nums)


def main() -> None:
    parser = ArgumentParser()
    parser.add_argument("input", type=Path)

    args = parser.parse_args()

    data = args.input.read_text().strip()

    print("Part 1: ", part1(data))
    print("Part 2: ", part2(data))


if __name__ == "__main__":
    main()
