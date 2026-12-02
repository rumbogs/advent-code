import math
import collections
from pathlib import Path

INPUT_PATH = Path(__file__).parent / "input.txt"


def find_three(input_path: Path) -> list[tuple[int, int]]:
    with input_path.open("r", encoding="utf-8") as f:
        c = collections.Counter(int(line.rstrip()) for line in f if line.strip())
        return c.most_common(3)


def run() -> None:
    multiplied = math.prod(i for i, _ in find_three(INPUT_PATH))
    print(f"day1 answer: {multiplied}")
