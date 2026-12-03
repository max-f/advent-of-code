from itertools import permutations

from utils import utils

"""
Code for https://adventofcode.com/2026/day/3
"""


def part1(grid: dict[tuple[int, int], str], maximum: int) -> int:
    squares = 0

    for pos, c in grid.items():
        if c != "#":
            continue
        y, x = pos
        for steps in range(1, maximum - max(y, x)):
            b = (y, x + steps)
            c = (y + steps, x)
            d = (y + steps, x + steps)
            if grid[b] == "#" and grid[c] == "#" and grid[d] == "#":
                squares += 1
    return squares


def part2(grid: dict[tuple[int, int], str]) -> int:
    squares = 0
    tree_points = {pos for pos, c in grid.items() if c == "#"}

    for (y1, x1), (y2, x2) in permutations(tree_points, 2):
        dy, dx = y2 - y1, x2 - x1
        ry, rx = dx, -dy  # rotated by 90°
        if dy >= 0 and dx > 0:
            squares += {(y1 + ry, x1 + rx), (y2 + ry, x2 + rx)} <= tree_points
    return squares


def main():
    input_txt = utils.get_input(3)
    lines = input_txt.strip().split("\n")
    maximum = len(lines)
    grid = {(y, x): c for y, line in enumerate(lines) for x, c in enumerate(line)}
    print(f"Part1: {part1(grid, maximum)}")
    print(f"Part2: {part2(grid)}")


if __name__ == "__main__":
    main()
