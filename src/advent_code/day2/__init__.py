from pathlib import Path

INPUT_PATH = Path(__file__).parent / "input.txt"

WAYPOINTS = "roygbv"


def run() -> None:
    move_sequence = INPUT_PATH.read_text(encoding="utf-8").strip()
    current_pos = 0

    for char in move_sequence:
        target_pos = WAYPOINTS.index(char)
        current_pos += (target_pos - current_pos) % len(WAYPOINTS) or len(WAYPOINTS)

    print(f"day2 distance: {current_pos}")
