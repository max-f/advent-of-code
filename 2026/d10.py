import math

import networkx as nx
from utils import utils

"""
Code for https://adventofcode.com/2026/day/10
"""

DIRECTIONS = [(0, 1), (1, 0), (0, -1), (-1, 0)]


def solve_graph(G, robots, shelters) -> int:
    F = nx.DiGraph()
    for r in robots:
        F.add_edge("src", ("r", r), capacity=1, weight=0)
        dist = nx.single_source_shortest_path_length(G, r)
        for s in shelters:
            if s in dist:
                F.add_edge(("r", r), ("s", s), capacity=1, weight=dist[s])
    for s in shelters:
        F.add_edge(("s", s), "sink", capacity=1, weight=0)

    flow = nx.max_flow_min_cost(F, "src", "sink")
    return int(nx.cost_of_flow(F, flow))


def part1(graphs) -> int:
    return math.prod(solve_graph(graph, robots, shelters) for graph, robots, shelters in graphs)


def parse_grid(grid_blob: str):
    grid = {}
    for y, line in enumerate(grid_blob.splitlines()):
        for x, c in enumerate(line):
            grid[(x, y)] = c

    G = nx.Graph()
    robots = []
    shelters = []
    for coord, c in grid.items():
        if c == "#":
            continue
        G.add_node(coord)
        if c == "@":
            robots.append(coord)
        elif c == "S":
            shelters.append(coord)
        for d in DIRECTIONS:
            n = utils.tuple_add(coord, d)
            if grid.get(n, "#") != "#":
                G.add_edge(coord, n)
    return G, robots, shelters


def main():
    text = utils.get_input(10)
    graphs = [parse_grid(blob) for blob in text.strip().split("\n\n")]

    print(f"Part1: {part1(graphs)}")


if __name__ == "__main__":
    main()
