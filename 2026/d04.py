from utils import utils

"""
Code for https://adventofcode.com/2026/day/4
"""


def is_consistent(s: str, n: int) -> bool:
    return all(len(set(s[i::n]) - {"?"}) <= 1 for i in range(n))


def shortest_period(s: str) -> int:
    return next(n for n in range(1, len(s) + 1) if is_consistent(s, n))


def part1(lines: list[str]) -> int:
    return sum(shortest_period(line) for line in lines)


def part2(lines: list[str]) -> int:
    return shortest_period("".join(lines))


def main():
    input_txt = utils.get_input(4)
    lines = input_txt.strip().split("\n")

    print(f"Part1: {part1(lines)}")
    print(f"Part2: {part2(lines)}")


if __name__ == "__main__":
    main()
