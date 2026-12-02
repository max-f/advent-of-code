from itertools import pairwise

from utils import utils

"""
Code for https://adventofcode.com/2026/day/2
"""

CYCLE = "roygbv"


def part1(distances: dict[str, dict[str, int]], directions: list[str]) -> int:
    return calculate_distance(distances, directions)


def part2(distances: dict[str, dict[str, int]], directions: list[str]) -> int:
    # simple reverse=True would put 'r' last
    sorted_directions = sorted(directions, key=lambda c: -CYCLE.index(c) % len(CYCLE))
    return calculate_distance(distances, sorted_directions)


def calculate_distance(distances: dict[str, dict[str, int]], directions: list[str]) -> int:
    return sum(distances[a][b] for a, b in pairwise(directions))


def create_distances() -> dict[str, dict[str, int]]:
    n = len(CYCLE)
    distances = {}
    for idx, c in enumerate(CYCLE):
        distances[c] = {}
        for distance in range(1, n + 1):
            distances[c][CYCLE[(idx + distance) % n]] = distance
    return distances


def parse_input(input_txt: str) -> list[str]:
    return ["r", *input_txt.strip()]


def main():
    input_txt = utils.get_input(2)
    directions = parse_input(input_txt)
    distances = create_distances()
    print(f"Part1: {part1(distances, directions)}")
    print(f"Part2: {part2(distances, directions)}")


if __name__ == "__main__":
    main()
