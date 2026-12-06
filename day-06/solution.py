from argparse import ArgumentParser
from pathlib import Path


def transform(t: int, x: int, y: int) -> tuple[int, int]:
    return [(x, y), (-x, y), (x, -y), (-x, -y), (y, x), (-y, x), (y, -x), (-y, -x)][t]


def get_placement(placement_data: str) -> dict[str, tuple[int, int]]:
    placement = {}
    for id, xy in [line.split(":") for line in placement_data.split("\n")]:
        x, y = map(int, xy.split(","))
        placement[id] = (x, y)

    return placement


def build_graph(graph_data: str) -> dict[str, list[str]]:
    graph = {}

    for id, ids in [line.split("-") for line in graph_data.split("\n")]:
        graph.setdefault(id, [])
        for c_id in ids.split(","):
            graph.setdefault(c_id, [])
            graph[id].append(c_id)
            graph[c_id].append(id)

    return graph


def middle_count(graph: dict[str, list[str]]) -> int:
    return sum([1 if len(adj) == 4 else 0 for adj in graph.values()])


def prune(graph: dict[str, list[str]]) -> None:
    to_remove = []
    for v, adj in graph.items():
        if len(adj) < 4:
            to_remove.append(v)

    for v in to_remove:
        del graph[v]

        for v1, adj in graph.items():
            graph[v1] = [v2 for v2 in adj if v2 != v]


def part1(graph_data: str) -> int:
    graph = build_graph(graph_data)

    while middle_count(graph) > 1:
        prune(graph)

    for v, adj in graph.items():
        if len(adj) == 4:
            return int(v)

    return -1


def part2(graph_data: str, placement_data: str, find: str) -> str:
    graph = build_graph(graph_data)
    anchor_placement = get_placement(placement_data)

    corner1 = ""
    for v, adj in graph.items():
        if len(adj) == 2:
            corner1 = v
            break

    local_placement = {corner1: (0, 0)}
    pos_to_id = {(0, 0): corner1}

    curr = graph[corner1][0]
    x = 1
    while len(graph[curr]) > 2:
        local_placement[curr] = (x, 0)
        pos_to_id[(x, 0)] = curr
        adj = graph[curr]
        next_id = ""
        for neighbor in adj:
            if neighbor not in local_placement and len(graph[neighbor]) < 4:
                next_id = neighbor
                break
        curr = next_id
        x += 1

    corner2 = curr
    local_placement[corner2] = (x, 0)
    pos_to_id[(x, 0)] = corner2

    n = x + 1

    for y in range(1, n):
        for x in range(n):
            light_id = pos_to_id[(x, y - 1)]
            for neighbor in graph[light_id]:
                if neighbor not in local_placement:
                    local_placement[neighbor] = (x, y)
                    pos_to_id[(x, y)] = neighbor

    found_transform = None
    found_offset = None
    for t in range(8):
        offset_candidate = (
            anchor_placement["1"][0] - transform(t, *local_placement["1"])[0],
            anchor_placement["1"][1] - transform(t, *local_placement["1"])[1],
        )

        t2 = (
            transform(t, *local_placement["2"])[0] + offset_candidate[0],
            transform(t, *local_placement["2"])[1] + offset_candidate[1],
        )
        t3 = (
            transform(t, *local_placement["3"])[0] + offset_candidate[0],
            transform(t, *local_placement["3"])[1] + offset_candidate[1],
        )

        if t2 == anchor_placement["2"] and t3 == anchor_placement["3"]:
            found_offset = offset_candidate
            found_transform = t
            break

    if found_offset is None or found_transform is None:
        raise ValueError("couldn't find offset or transform")

    fx, fy = (
        transform(found_transform, *local_placement[find])[0] + found_offset[0],
        transform(found_transform, *local_placement[find])[1] + found_offset[1],
    )

    return f"{fx},{fy}"


def main() -> None:
    parser = ArgumentParser()
    parser.add_argument("input", type=Path)
    parser.add_argument("--find", type=str, default="7")

    args = parser.parse_args()

    data = args.input.read_text().strip()

    graph_data, placement_data = data.split("\n\n")

    print("Part 1: ", part1(graph_data))
    print("Part 2: ", part2(graph_data, placement_data, args.find))


if __name__ == "__main__":
    main()
