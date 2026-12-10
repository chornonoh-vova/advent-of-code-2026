from argparse import ArgumentParser
from collections import deque
from heapq import heappop, heappush
from itertools import combinations
from pathlib import Path

ROBOT = "@"
SHELTER = "S"
PATH = "."
CRYSTAL = "#"

DIRECTIONS = [(-1, 0), (0, 1), (1, 0), (0, -1)]


def can_move(region: list[list[str]], pos: tuple[int, int], dir: tuple[int, int]) -> bool:
    i, j = pos
    di, dj = dir

    ni, nj = i + di, j + dj

    if ni < 0 or ni >= len(region) or nj < 0 or nj >= len(region[0]):
        return False

    return region[ni][nj] != CRYSTAL


def find_robot_instructions(
    region: list[list[str]], robot: tuple[int, int], shelter: tuple[int, int]
) -> int:
    queue = deque([(*robot, 0)])
    visited = {robot}

    while queue:
        i, j, instructions = queue.popleft()
        for di, dj in DIRECTIONS:
            if not can_move(region, (i, j), (di, dj)):
                continue

            ni, nj, next_instructions = i + di, j + dj, instructions + 1

            if (ni, nj) in visited:
                continue

            if (ni, nj) == shelter:
                return next_instructions

            visited.add((ni, nj))
            queue.append((ni, nj, next_instructions))

    return -1


def print_region(region: list[list[str]]) -> None:
    for line in region:
        print("".join(line))


def count_region_instructions(region: list[list[str]]) -> int:
    robots: list[tuple[int, int]] = []
    shelters: list[tuple[int, int]] = []

    for i in range(len(region)):
        for j in range(len(region[0])):
            if region[i][j] == ROBOT:
                robots.append((i, j))
            elif region[i][j] == SHELTER:
                shelters.append((i, j))

    total_instructions = 0
    for robot, shelter in zip(robots, shelters):
        total_instructions += find_robot_instructions(region, robot, shelter)

    return total_instructions


def part1(data: str) -> int:
    regions = ([list(line) for line in r.splitlines()] for r in data.split("\n\n"))
    result = 1
    for region in regions:
        result *= count_region_instructions(region)
    return result


def move(region: list[list[str]], pos: tuple[int, int], dir: tuple[int, int]) -> tuple[int, int]:
    if not can_move(region, pos, dir):
        return pos

    i, j = pos
    di, dj = dir

    return (i + di, j + dj)


def build_robot_graph(
    region: list[list[str]], robot: tuple[int, int]
) -> tuple[list[list[int]], int]:
    index = {robot: 0}
    cells = [robot]
    queue = deque([robot])

    while queue:
        pos = queue.popleft()
        for di, dj in DIRECTIONS:
            next_move = move(region, pos, (di, dj))
            if next_move not in index:
                index[next_move] = len(cells)
                cells.append(next_move)
                queue.append(next_move)

    trans = [[index[move(region, cell, (di, dj))] for di, dj in DIRECTIONS] for cell in cells]

    goals = [index[cell] for cell in cells if region[cell[0]][cell[1]] == SHELTER]

    return trans, goals[0]


State = tuple[int, ...]
Trans = list[list[int]]

INF = 10**9


def pair_distances(trans_a: Trans, goal_a: int, trans_b: Trans, goal_b: int) -> list[int]:
    na, nb = len(trans_a), len(trans_b)

    rev: list[list[int]] = [[] for _ in range(na * nb)]

    for a in range(na):
        for b in range(nb):
            for d in range(4):
                state = trans_a[a][d] * nb + trans_b[b][d]
                rev[state].append(a * nb + b)

    dist: list[int] = [INF] * (na * nb)
    goal = goal_a * nb + goal_b

    dist[goal] = 0

    queue = deque([goal])

    while queue:
        x = queue.popleft()
        for y in rev[x]:
            if dist[y] == INF:
                dist[y] = dist[x] + 1
                queue.append(y)

    return dist


Pair = tuple[int, int, int, list[int]]


def find_group_instructions(region: list[list[str]], robots: list[tuple[int, int]]) -> int:
    graphs = [build_robot_graph(region, robot) for robot in robots]
    trans = [t for t, _ in graphs]
    goal: State = tuple(g for _, g in graphs)
    start: State = (0,) * len(robots)

    pairs: list[Pair] = []

    for i, j in combinations(range(len(robots)), 2):
        dist = pair_distances(trans[i], goal[i], trans[j], goal[j])
        pairs.append((i, j, len(trans[j]), dist))

    def heuristic(state: State) -> int:
        return max((dist[state[i] * nb + state[j]] for i, j, nb, dist in pairs), default=0)

    best: dict[State, int] = {start: 0}
    heap: list[tuple[int, int, State]] = [(heuristic(start), 0, start)]

    while heap:
        _, g, state = heappop(heap)

        if state == goal:
            return g

        if g > best[state]:
            continue

        for d in range(4):
            next_state: State = tuple(trans[i][x][d] for i, x in enumerate(state))
            next_g = g + 1

            if next_g >= best.get(next_state, INF):
                continue

            h = heuristic(next_state)

            if h >= INF:
                continue

            best[next_state] = next_g
            heappush(heap, (next_g + h, next_g, next_state))

    return -1


def count_group_instructions(region: list[list[str]]) -> int:
    robots: list[tuple[int, int]] = []

    for i in range(len(region)):
        for j in range(len(region[0])):
            if region[i][j] == ROBOT:
                robots.append((i, j))

    return find_group_instructions(region, robots)


def part2(data: str) -> int:
    regions = ([list(line) for line in r.splitlines()] for r in data.split("\n\n"))
    result = 1
    for region in regions:
        result *= count_group_instructions(region)
    return result


def main() -> None:
    parser = ArgumentParser()
    parser.add_argument("input", type=Path)

    args = parser.parse_args()

    data = args.input.read_text().strip()

    print("Part 1:", part1(data))
    print("Part 2:", part2(data))


if __name__ == "__main__":
    main()
