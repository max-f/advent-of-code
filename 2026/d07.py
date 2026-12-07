from utils import utils

"""
Code for https://adventofcode.com/2026/day/7
"""


def parse_xy(s: str) -> tuple[int, int]:
    x, y = s.split(",")
    return int(x), int(y)


def part1(clues: list[list[str]], target: str = "SHOVEL") -> str:
    pos = {}

    while target not in pos:
        progress = False
        for clue in clues:
            name = clue[0]
            if name in pos:
                continue
            match clue:
                case [_, "is", "at", xy]:
                    pos[name] = parse_xy(xy)
                case [_, "is", "between", a, "and", b] if a in pos and b in pos:
                    (ax, ay), (bx, by) = pos[a], pos[b]
                    pos[name] = (ax + bx) // 2, (ay + by) // 2
                case [_, "is", dxy, "from", a] if a in pos:
                    (x, y), (dx, dy) = pos[a], parse_xy(dxy)
                    pos[name] = x + dx, y + dy
                case _:
                    continue
            progress = True

        if not progress:
            raise ValueError(f"No solution found")

    x, y = pos[target]
    return f"{x},{y}"


def main():
    text = utils.get_input(7)
    clues = [line.split() for line in text.strip().splitlines()]
    print(f"Part1: {part1(clues)}")


if __name__ == "__main__":
    main()
