import operator

from utils import utils

"""
Code for https://adventofcode.com/2026/day/11
"""

START = 2026
OPS = {"+": operator.add, "-": operator.sub}
CMPS = {"<": operator.lt, ">": operator.gt}


def operand(token: str, acc: int) -> int:
    return acc if token == "acc" else int(token)


def step(line: str, acc: int) -> int:
    expr, _, cond = line.partition(" if ")
    if cond:
        _, cmp, limit = cond.split()
        if not CMPS[cmp](acc, int(limit)):
            return acc

    _, _, left, op, right = expr.split()
    return OPS[op](operand(left, acc), operand(right, acc))


def part1(lines: list[str]) -> int:
    acc = START
    for line in lines:
        acc = step(line, acc)
    return acc


def main():
    lines = utils.get_input(11).strip().splitlines()
    print(f"Part1: {part1(lines)}")


if __name__ == "__main__":
    main()
