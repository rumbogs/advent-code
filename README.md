# advent-code

Advent of Code 2026 solutions in Python, written to sharpen idiomatic Python.

All solutions are written by hand. An LLM reviews the code strictly as a tutor—guidance through questions only, no generated solution code.

## Run

```bash
uv run advent-code
```

## Structure

- `src/advent_code/day<N>/` — solution and puzzle input for each day
- `.agents/skills/aoc-python-tutor/` — Antigravity/Gemini skill enforcing Socratic, question-only Python reviews
- `.agents/hooks.json` — `PreToolUse` hook that hard-blocks agent writes to `src/`

## Days

- [Day 1](https://adventofcode.com/2026/day/1) ([`day1`](src/advent_code/day1/__init__.py)) — Count integer frequencies from `input.txt`; multiply the 3 most common (Part 1) and 3 least common (Part 2).
- [Day 2](https://adventofcode.com/2026/day/2) ([`day2`](src/advent_code/day2/__init__.py)) — Sum forward distances around a 6-waypoint cycle (`"roygbv"`), moving at least one full lap when already at the target (Part 1), then greedily reorder the sequence to maximize total distance (Part 2).
- [Day 3](https://adventofcode.com/2026/day/3) ([`day3`](src/advent_code/day3/__init__.py)) — Find `#` coordinates on a 2D grid and count axis-aligned squares (Part 1) and squares of any orientation (Part 2).
