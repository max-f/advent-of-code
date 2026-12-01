import math
from collections import Counter

from utils import utils

"""
Code for https://adventofcode.com/2026/day/1
"""


def product_of_ids(ids: list[int], most_frequent: bool) -> int:
    counts = Counter(ids)
    required = sorted(counts, key=lambda i: counts[i], reverse=most_frequent)[:3]
    return math.prod(required)


def part1(ids: list[int]) -> int:
    return product_of_ids(ids, most_frequent=True)


def part2(ids: list[int]) -> int:
    return product_of_ids(ids, most_frequent=False)


def parse_input(input_txt: str) -> list[int]:
    return [int(x) for x in input_txt.split()]


def main():
    input_txt = utils.get_input(1)
    ids = parse_input(input_txt)
    print(f"Part1: {part1(ids)}")
    print(f"Part2: {part2(ids)}")


if __name__ == "__main__":
    main()
