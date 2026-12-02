import math
import collections
from pathlib import Path

INPUT_PATH = Path(__file__).parent / "input.txt"


def run() -> None:
    with INPUT_PATH.open("r", encoding="utf-8") as f:
        c = collections.Counter(int(line.rstrip()) for line in f if line.strip())
    most_common = math.prod(i for i, _ in c.most_common(3))
    print(f"day1 part1 most common three: {most_common}")
    least_common = math.prod(i for i, _ in c.most_common()[-3:])
    print(f"day1 part2 least common three: {least_common}")
