# Project Guidelines

## Project Structure

- Keep Advent of Code solutions in `python/dayXX.py`, with `XX` zero-padded.
- Treat puzzle inputs in `data/dayXX.txt` as the corresponding standalone script's input.
- A solution script should handle one day and two parts; do not introduce a separate application framework unless requested.

## Solution Pattern

- Use `import fileinput` and read puzzle input with `[line.rstrip() for line in fileinput.input()]`.
- Separate Part 1 and Part 2 with comments such as `# --- Part one ---` and `# --- Part two ---`.
- Define small parsing, simulation, or calculation functions rather than keeping puzzle logic inline.
- Include assertions for the sample input and, when a known answer is available, the full puzzle input.
- Print the results with `print(f"solution part1: {solution_part1}")` and `print(f"solution part2: {solution_part2}")`.

## Python Conventions

- Follow the formatting in `pyproject.toml`: use a 120-character Black line length.
- Use `.env` for environment-specific configuration instead of hardcoding it in source code, and load it into the active environment before running code.
- Prefer standard-library types and existing imports where practical.
- Keep coordinate calculations explicit and filter grid coordinates before they are indexed.
- Return sets or counts when uniqueness or totals are the puzzle objective.
- Reuse the existing parsing and helper functions across both parts when they remain accurate.

## Validation

- Run a solution by passing the matching input file:
  `python python/dayXX.py data/dayXX.txt`
- Verify sample assertions and known-result assertions by running the complete script.
- Do not change or regenerate puzzle input files when implementing a solution.
