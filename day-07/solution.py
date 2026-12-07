import re
from argparse import ArgumentParser
from fractions import Fraction
from pathlib import Path


class Instruction:
    instruction: str
    location_type: str
    location: str
    location_relative: str
    locations_between: tuple[str, str]
    relative_coords: tuple[int, int]
    location_coords: tuple[int, int]

    def __init__(self, instruction: str):
        self.instruction = instruction

        exact_match = re.match(r"([A-Z]+) is at ([\d]+),([\d]+)", instruction)
        relative_match = re.match(
            r"([A-Z]+) is ([\+|\-][\d]+),([\+|\-][\d]+) from ([A-Z]+)", instruction
        )
        between_match = re.match(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)", instruction)

        if exact_match:
            self.location_type = "exact"
            self.location = exact_match.group(1)
            self.location_coords = (int(exact_match.group(2)), int(exact_match.group(3)))
        elif relative_match:
            self.location_type = "relative"
            self.location = relative_match.group(1)
            self.relative_coords = (int(relative_match.group(2)), int(relative_match.group(3)))
            self.location_relative = relative_match.group(4)
        elif between_match:
            self.location_type = "between"
            self.location = between_match.group(1)
            self.locations_between = (between_match.group(2), between_match.group(3))
        else:
            raise ValueError(f"couldn't match '{instruction}'")

    def __repr__(self) -> str:
        return f"Instruction({self.instruction})"


def resolve_location(instructions: list[Instruction], location: str) -> tuple[int, int]:
    resolved_locations = {}

    for instruction in instructions:
        if instruction.location_type == "exact":
            resolved_locations[instruction.location] = instruction.location_coords

    def resolve(location: str) -> None:
        if location in resolved_locations:
            return

        instruction = next(i for i in instructions if i.location == location)

        if instruction.location_type == "relative":
            resolve(instruction.location_relative)

            relative_coords = resolved_locations[instruction.location_relative]

            resolved_locations[instruction.location] = (
                relative_coords[0] + instruction.relative_coords[0],
                relative_coords[1] + instruction.relative_coords[1],
            )
        elif instruction.location_type == "between":
            resolve(instruction.locations_between[0])
            resolve(instruction.locations_between[1])

            l1 = resolved_locations[instruction.locations_between[0]]
            l2 = resolved_locations[instruction.locations_between[1]]

            resolved_locations[instruction.location] = ((l1[0] + l2[0]) // 2, (l1[1] + l2[1]) // 2)

    resolve(location)

    return resolved_locations[location]


def part1(data: str) -> str:
    instructions = [Instruction(instruction) for instruction in data.split("\n")]

    shovel_location = resolve_location(instructions, "SHOVEL")

    return f"{shovel_location[0]},{shovel_location[1]}"


class Equation:
    coeffs: dict[str, Fraction]
    consts: tuple[Fraction, Fraction]

    def __init__(self, instruction: Instruction) -> None:
        if instruction.location_type == "exact":
            self.coeffs = {instruction.location: Fraction(1)}
            self.consts = (
                Fraction(instruction.location_coords[0]),
                Fraction(instruction.location_coords[1]),
            )
        elif instruction.location_type == "relative":
            self.coeffs = {
                instruction.location: Fraction(1),
                instruction.location_relative: Fraction(-1),
            }
            self.consts = (
                Fraction(instruction.relative_coords[0]),
                Fraction(instruction.relative_coords[1]),
            )
        elif instruction.location_type == "between":
            self.coeffs = {
                instruction.location: Fraction(2),
                instruction.locations_between[0]: Fraction(-1),
                instruction.locations_between[1]: Fraction(-1),
            }
            self.consts = (Fraction(0), Fraction(0))
        else:
            raise ValueError(f"unknown instruction '{instruction}'")


Row = tuple[dict[str, Fraction], tuple[Fraction, Fraction]]


def subtract(row: Row, factor: Fraction, other: Row) -> Row:
    coeffs, const = dict(row[0]), row[1]
    other_coeffs, other_const = other

    for name, value in other_coeffs.items():
        new_value = coeffs.get(name, Fraction(0)) - factor * value
        if new_value == 0:
            coeffs.pop(name, None)
        else:
            coeffs[name] = new_value

    return coeffs, (
        const[0] - factor * other_const[0],
        const[1] - factor * other_const[1],
    )


def solve_equations(equations: list[Equation], location: str) -> tuple[int, int]:
    def solve(equations: list[Equation]) -> dict[str, Row]:
        pivots: dict[str, Row] = {}

        for equation in equations:
            row: Row = (dict(equation.coeffs), equation.consts)

            for name in [n for n in row[0] if n in pivots]:
                row = subtract(row, row[0][name], pivots[name])

            coeffs, consts = row

            if not coeffs:
                continue

            pivot = next(iter(coeffs))
            scale = coeffs[pivot]
            row = (
                {n: v / scale for n, v in coeffs.items()},
                (consts[0] / scale, consts[1] / scale),
            )

            for name, other in pivots.items():
                if pivot in other[0]:
                    pivots[name] = subtract(other, other[0][pivot], row)

            pivots[pivot] = row

        return pivots

    pivots = solve(equations)

    x, y = pivots[location][1]

    return int(x), int(y)


def part2(data: str) -> str:
    equations = [Equation(Instruction(line)) for line in data.split("\n")]

    x_location = solve_equations(equations, "X")

    return f"{x_location[0]},{x_location[1]}"


def main() -> None:
    parser = ArgumentParser()
    parser.add_argument("input", type=Path)

    args = parser.parse_args()

    data = args.input.read_text().strip()

    print("Part 1:", part1(data))
    print("Part 2:", part2(data))


if __name__ == "__main__":
    main()
