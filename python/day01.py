"""
Advent of Code 2026 - Day 1
"""

from collections import Counter
import fileinput


SAMPLE = """\
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""


def parse_ids(text: str) -> list[int]:
    """Parse a whitespace-separated list of container IDs."""
    return [int(line) for line in text.splitlines() if line.strip()]


def solve_part1(text: str) -> tuple[list[tuple[int, int]], int]:
    """Return the three most common IDs and their multiplied value."""
    counts = Counter(parse_ids(text))
    three_most_common = counts.most_common(3)
    result = 1
    for id_number, _ in three_most_common:
        result *= id_number
    return three_most_common, result


def solve_part2(text: str) -> tuple[list[tuple[int, int]], int]:
    """Return the three least common IDs and their multiplied value."""
    counts = Counter(parse_ids(text))
    three_least_common = sorted(counts.items(), key=lambda item: item[1])[:3]
    result = 1
    for id_number, _ in three_least_common:
        result *= id_number
    return three_least_common, result


def read_input() -> str:
    """Read puzzle input using fileinput."""
    return "\n".join(line.rstrip() for line in fileinput.input())


def main() -> None:
    sample_most_common, sample_part1 = solve_part1(SAMPLE)
    assert sample_most_common == [(57, 6), (43, 5), (76, 4)]
    assert sample_part1 == 186276

    # --- Part one ---
    print(f"solution part1: {sample_part1}")

    sample_least_common, sample_part2 = solve_part2(SAMPLE)
    assert sample_least_common == [(55, 1), (45, 2), (78, 3)]
    assert sample_part2 == 193050

    # --- Part two ---
    print(f"solution part2: {sample_part2}")

    text = read_input()

    _, part1 = solve_part1(text)
    _, part2 = solve_part2(text)
    print(f"solution part1: {part1}")
    print(f"solution part2: {part2}")


if __name__ == "__main__":
    main()
