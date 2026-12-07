import itertools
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

    for i, row in enumerate(tree_map):
        positions_in_row = [(i, j) for j, char in enumerate(row) if char == "#"]

        for top_left_pos, top_right_pos in itertools.combinations(positions_in_row, 2):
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

    return counter


def count_diagonal_squares(tree_map: list[str]) -> int:
    positions = get_tree_positions(tree_map)
    squares = set()

    for a, b in itertools.combinations(positions, 2):
        dr, dc = b[0] - a[0], b[1] - a[1]

        for pr, pc in ((dc, -dr), (-dc, dr)):
            bottom_left = (a[0] + pr, a[1] + pc)
            bottom_right = (b[0] + pr, b[1] + pc)

            if bottom_left in positions and bottom_right in positions:
                squares.add(frozenset((a, b, bottom_left, bottom_right)))

    return len(squares)


def run() -> None:
    tree_map = INPUT_PATH.read_text(encoding="utf-8").strip()
    print(f"day3 part1 squares: {count_squares(tree_map.splitlines())}")
    print(
        f"day3 part2 diagonal squares: {count_diagonal_squares(tree_map.splitlines())}"
    )
