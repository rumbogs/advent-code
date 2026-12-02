import collections
from pathlib import Path

INPUT_PATH = Path(__file__).parent / "input.txt"

WAYPOINTS = "roygbv"


def get_max_distance(sequence: str) -> int:
    current_pos = 0

    for char in sequence:
        target_pos = WAYPOINTS.index(char)
        current_pos += (target_pos - current_pos) % len(WAYPOINTS) or len(WAYPOINTS)
    return current_pos


def rearrange_and_distance(sequence: str) -> int:
    total = 0
    counts = collections.Counter(sequence)

    for _ in range(len(sequence)):
        for j in range(len(WAYPOINTS), 0, -1):
            test_char = WAYPOINTS[(j + total) % len(WAYPOINTS)]
            if counts[test_char] > 0:
                total += j
                counts[test_char] -= 1
                break
    return total


def run() -> None:
    sequence = INPUT_PATH.read_text(encoding="utf-8").strip()
    print(f"day2 part1 distance: {get_max_distance(sequence)}")
    print(f"day2 part2 distance: {rearrange_and_distance(sequence)}")
