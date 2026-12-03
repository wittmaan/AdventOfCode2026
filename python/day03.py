"""
Advent of Code 2026 - Day 3
"""

from itertools import combinations
import fileinput


SAMPLE_FIVE = """\
#.#.#
.....
#.#.#
.....
#.#.#
"""

SAMPLE_THIRTY = """\
#####
#####
#####
#####
#####
"""

SAMPLE_ROTATED = """\
..#..
.....
#...#
.....
..#..
"""

SAMPLE_MIXED = """\
#.###
.##.#
##.##
.#.#.
.##.#
"""

SAMPLE_ONE_NINETY_SIX = """\
#######
#######
#######
#######
#######
#######
#######
"""


def count_squares(text: str) -> int:
    """Count grid-aligned squares whose four corners contain trees."""
    rows = [line.strip() for line in text.splitlines() if line.strip()]
    trees_by_row = [{x for x, cell in enumerate(row) if cell == "#"} for row in rows]
    total = 0

    for y, top_row in enumerate(trees_by_row):
        for left_x in top_row:
            for right_x in top_row:
                side_length = right_x - left_x
                bottom_y = y + side_length
                if side_length > 0 and bottom_y < len(trees_by_row):
                    bottom_row = trees_by_row[bottom_y]
                    if left_x in bottom_row and right_x in bottom_row:
                        total += 1

    return total


def count_all_squares(text: str) -> int:
    """Count squares with tree corners at any rotation."""
    rows = [line.strip() for line in text.splitlines() if line.strip()]
    trees = {
        (x, y)
        for y, row in enumerate(rows)
        for x, cell in enumerate(row)
        if cell == "#"
    }
    matches = 0

    for (x1, y1), (x2, y2) in combinations(trees, 2):
        dx = x2 - x1
        dy = y2 - y1
        for direction in (-1, 1):
            rotated_dx = -dy * direction
            rotated_dy = dx * direction
            if (x2 + rotated_dx, y2 + rotated_dy) in trees and (x1 + rotated_dx, y1 + rotated_dy) in trees:
                matches += 1

    return matches // 4


def read_input() -> str:
    """Read puzzle input using fileinput."""
    return "\n".join(line.rstrip() for line in fileinput.input())


def main() -> None:
    assert count_squares(SAMPLE_FIVE) == 5
    assert count_squares(SAMPLE_THIRTY) == 30
    assert count_all_squares(SAMPLE_ROTATED) == 1
    assert count_all_squares(SAMPLE_MIXED) == 5
    assert count_all_squares(SAMPLE_ONE_NINETY_SIX) == 196

    text = read_input()
    # --- Part one ---
    solution_part1 = count_squares(text)
    print(f"solution part1: {solution_part1}")

    # --- Part two ---
    solution_part2 = count_all_squares(text)
    print(f"solution part2: {solution_part2}")


if __name__ == "__main__":
    main()