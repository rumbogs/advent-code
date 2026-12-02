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
