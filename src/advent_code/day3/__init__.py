from pathlib import Path

INPUT_PATH = Path(__file__).parent / "input.txt"


def get_tree_positions(tree_map: list[str]) -> set[tuple[int, int]]:
    return {
        (i, j)
        for i, row in enumerate(tree_map)
        for j, char in enumerate(row)
        if char == "#"
    }


def count_squares(tree_map: list[str]) -> int:
    positions = get_tree_positions(tree_map)
    counter = 0

    for row in range(len(tree_map)):
        positions_in_row = sorted(pos for pos in positions if pos[0] == row)
        position_count = len(positions_in_row)

        if position_count <= 1:
            continue

        top_left_index = 0
        top_right_index = 1

        while top_left_index < position_count - 1:
            top_left_pos = positions_in_row[top_left_index]
            while top_right_index < position_count:
                top_right_pos = positions_in_row[top_right_index]

                square_length = top_right_pos[1] - top_left_pos[1]

                bottom_left_exists = (
                    top_left_pos[0] + square_length,
                    top_left_pos[1],
                ) in positions
                bottom_right_exists = (
                    top_right_pos[0] + square_length,
                    top_right_pos[1],
                ) in positions

                if bottom_left_exists and bottom_right_exists:
                    counter += 1

                top_right_index += 1
            top_left_index += 1
            top_right_index = top_left_index + 1

    return counter


def run() -> None:
    tree_map = INPUT_PATH.read_text(encoding="utf-8").strip()
    print(f"day3 part1 squares: {count_squares(tree_map.splitlines())}")
