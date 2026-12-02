from functools import reduce
from itertools import count, pairwise
from operator import countOf
import sys
import time
from pathlib import Path

HERE = Path(__file__).parent
EXAMPLE = "-e" in sys.argv
data = (HERE / ("example.txt" if EXAMPLE else "input.txt")).read_text().strip()
lines = data.splitlines()


beacons = "roygbv"
def insts_to_path(insts):
    return [beacons.find(c) for c in "r" + insts]

def calc_distance(path):
    return sum(1 + (b - a - 1) % 6 for a, b in pairwise(path))

def part1():
    return calc_distance(insts_to_path(data))

def part2():
    corrected = "".join([c * countOf(data, c) for c in beacons[:1] + beacons[1:][::-1]])
    return calc_distance(insts_to_path(corrected))


for name, fn in (("Part 1", part1), ("Part 2", part2)):
    t = time.perf_counter()
    result = fn()
    print(f"{name}: {result}  ({(time.perf_counter() - t) * 1000:.1f} ms)")
