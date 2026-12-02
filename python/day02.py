"""
Advent of Code 2026 - Day 2
"""

import fileinput


COLORS = "roygbv"


def solve_part1(program: str) -> int:
    """Calculate the total distance traveled through repeated color waypoints."""
    position = 0
    total = 0

    for color in program:
        target = COLORS.index(color)
        distance = (target - position) % len(COLORS)
        if distance == 0:
            distance = len(COLORS)
        total += distance
        position = target

    return total


def solve_part2(program: str) -> int:
    """Rearrange instructions greedily, always choosing the remaining furthest waypoint."""
    counts = {color: program.count(color) for color in COLORS}
    position = 0
    total = 0

    for _ in program:
        remaining = [color for color in COLORS if counts[color] > 0]
        target_color = max(remaining, key=lambda color: (COLORS.index(color) - position) % len(COLORS) or len(COLORS))
        target = COLORS.index(target_color)
        distance = (target - position) % len(COLORS)
        if distance == 0:
            distance = len(COLORS)

        counts[target_color] -= 1
        total += distance
        position = target

    return total


def read_input() -> str:
    """Read the puzzle input using fileinput."""
    lines = [line.rstrip() for line in fileinput.input()]
    return "".join(lines)


def main() -> None:
    assert solve_part1("obbvb") == 16
    assert solve_part1("roygbv") == 11
    assert solve_part1("vbgyor") == 30
    assert solve_part1("vvvvvv") == 35
    assert solve_part2("rybryb") == 32
    assert solve_part2("vrvbvg") == 33
    assert solve_part2("groovyyoyo") == 55
    assert solve_part2("roygbvroygbvroygbv") == 103

    # --- Part one ---
    program = read_input()
    solution_part1 = solve_part1(program)
    print(f"solution part1: {solution_part1}")

    # --- Part two ---
    solution_part2 = solve_part2(program)
    print(f"solution part2: {solution_part2}")


if __name__ == "__main__":
    main()
