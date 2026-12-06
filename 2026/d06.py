from itertools import permutations

import networkx as nx
from utils import utils

"""
Code for https://adventofcode.com/2026/day/6
"""


def part1(G) -> int:
    closeness = nx.closeness_centrality(G)
    return max(closeness, key=lambda node: closeness[node])


def steps_from(G, nodes):
    return {n: int(d) for n, d in nx.multi_source_dijkstra_path_length(G, set(nodes)).items()}


def side_between(G, corner_a, corner_b):
    from_a, from_b = steps_from(G, [corner_a]), steps_from(G, [corner_b])
    return [n for n in G if from_a[n] + from_b[n] == from_a[corner_b]]


def all_grid_layouts(G):
    corners = [n for n in G if G.degree(n) == 2]
    for origin in corners:
        from_origin = steps_from(G, [origin])
        opposite = max(corners, key=lambda c: from_origin[c])
        adjacent = [c for c in corners if c not in (origin, opposite)]
        for x_axis_end, y_axis_end in permutations(adjacent):
            steps_from_left = steps_from(G, side_between(G, origin, y_axis_end))
            steps_from_bottom = steps_from(G, side_between(G, origin, x_axis_end))
            yield {n: (steps_from_left[n], steps_from_bottom[n]) for n in G}


def part2(G, target: int, known: dict[int, tuple[int, int]]) -> tuple[int, int]:
    for cell_of in all_grid_layouts(G):
        shifts_needed = {(px - cell_of[n][0], py - cell_of[n][1]) for n, (px, py) in known.items()}
        if len(shifts_needed) == 1:
            ((dx, dy),) = shifts_needed
            x, y = cell_of[target]
            return x + dx, y + dy
    raise ValueError("wut?")


def main():
    input_txt = utils.get_input(6)
    G = nx.Graph()
    for line in input_txt.strip().splitlines():
        node, neighbours = line.split("-")
        for neighbour in neighbours.split(","):
            G.add_edge(int(node), int(neighbour))

    print(f"Part1: {part1(G)}")
    print(f"Part2: {part2(G, 2026, {1: (47, 30), 2: (29, 59), 3: (56, 35)})}")


if __name__ == "__main__":
    main()
