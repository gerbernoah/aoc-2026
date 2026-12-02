from collections import Counter
from functools import reduce
from math import prod
import sys
import time
from pathlib import Path

HERE = Path(__file__).parent
EXAMPLE = "-e" in sys.argv
data = (HERE / ("example.txt" if EXAMPLE else "input.txt")).read_text().strip()
lines = data.splitlines()


def part1():
    return prod(int(num) for num, _ in Counter(lines).most_common(3))

def part2():
    return prod(int(num) for num, _ in Counter(lines).most_common()[-3:])


for name, fn in (("Part 1", part1), ("Part 2", part2)):
    t = time.perf_counter()
    result = fn()
    print(f"{name}: {result}  ({(time.perf_counter() - t) * 1000:.1f} ms)")
