# Advent of Code 2026 🎄

My solutions for [Advent of Code 2026](https://adventofcode.com/2026), written in **Python 3.15**.

This is my third year participating in Advent of Code, following [2024 (Rust)](https://github.com/chornonoh-vova/advent-of-code-2024) and [2025 (TypeScript)](https://github.com/chornonoh-vova/advent-of-code-2025).

This year, I'm exploring modern Python tooling while solving algorithmic puzzles and having fun along the way! 🐍

## Tech Stack

- **Python 3.15** for solutions
- **uv** for Python version and dependency management
- **Ruff** for linting and formatting
- **pytest** for testing

## Getting Started

Make sure you have [uv](https://docs.astral.sh/uv/) installed.

Clone the repository and install dependencies:

```bash
git clone https://github.com/chornonoh-vova/advent-of-code-2026.git
cd advent-of-code-2026
uv sync
```

## Running Solutions

Each day's solution lives in its own directory.

Run a solution with an input file:

```bash
uv run python dayXX/solution.py dayXX/input.txt
```

Or use an example input:

```bash
uv run python dayXX/solution.py dayXX/example.txt
```

Some puzzles may require additional arguments:

```bash
uv run python dayXX/solution.py dayXX/example.txt --iterations 10
```

Available arguments depend on the specific solution.

### Code Quality

```bash
# Format code
uv run ruff format .

# Lint
uv run ruff check .

# Run tests
uv run pytest
```

## Puzzle Inputs

Personal puzzle inputs are excluded from version control, in accordance with the [Advent of Code guidelines](https://adventofcode.com/about).

To run a solution, download your own input from the corresponding puzzle page and save it locally as `input.txt` in the day's directory.

## Previous Years

- [Advent of Code 2024](https://github.com/chornonoh-vova/advent-of-code-2024) (Rust)
- [Advent of Code 2025](https://github.com/chornonoh-vova/advent-of-code-2025) (TypeScript)

Happy coding! ⭐
