import re
from functools import partial

from utils import utils

"""
Code for https://adventofcode.com/2026/day/5
"""


def append(old, n) -> int:
    return int(str(old) + str(n))


def multiply(old, n) -> int:
    return old * n


def divide(old, n) -> int:
    return old // n


def replace(old, x, y) -> int:
    return int(str(old).replace(x, y))


def bksp(old) -> int:
    old_s = str(old)
    if len(old_s) == 1:
        return 0
    return int(old_s[:-1])


def octal(old) -> int:
    return int(oct(old)[2:])


def parse(input_txt: str) -> list:
    ops = []
    for body in re.findall(r"\[(.*?)\]", input_txt):
        match body:
            case "bksp":
                ops.append(bksp)
            case "oct":
                ops.append(octal)
            case _ if "->" in body:
                x, y = body.split("->")
                ops.append(partial(replace, x=x, y=y))
            case _ if body[0] == "*":
                ops.append(partial(multiply, n=int(body[1:])))
            case _ if body[0] == "/":
                ops.append(partial(divide, n=int(body[1:])))
            case _:
                ops.append(partial(append, n=int(body)))
    return ops


def reachable(ops, max_presses, max_value=None, start=0) -> set[int]:
    known = frontier = {start}
    for _ in range(max_presses):
        frontier = {op(v) for v in frontier for op in ops} - known
        if max_value is not None:
            frontier = {v for v in frontier if v <= max_value}
        if not frontier:
            break
        known |= frontier
    return known


def part1(ops) -> int:
    return sum(reachable(ops, max_presses=3))


def part2(ops) -> int:
    return sum(reachable(ops, max_presses=1000, max_value=9999))


def main():
    input_txt = utils.get_input(5)
    ops = parse(input_txt)

    print(f"Part1: {part1(ops)}")
    print(f"Part2: {part2(ops)}")


if __name__ == "__main__":
    main()
