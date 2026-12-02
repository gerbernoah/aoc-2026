"""Create a new day:  python new.py 3
Copies template.py to day03/solution.py, creates an empty example.txt
and downloads input.txt if a session cookie is available
(AOC_SESSION from the environment or from .env in this folder)."""

import os
import shutil
import sys
import urllib.request
from pathlib import Path

YEAR = 2026
ROOT = Path(__file__).parent

day = int(sys.argv[1])
folder = ROOT / f"day{day:02d}"
folder.mkdir(exist_ok=True)

solution = folder / "solution.py"
if not solution.exists():
    shutil.copy(ROOT / "template.py", solution)
    print(f"created {solution.relative_to(ROOT)}")

(folder / "example.txt").touch()

inp = folder / "input.txt"
env_file = ROOT / ".env"
if env_file.exists():
    for line in env_file.read_text().splitlines():
        key, sep, value = line.partition("=")
        if sep and not line.lstrip().startswith("#"):
            os.environ.setdefault(key.strip(), value.strip().strip("\"'"))
session = os.environ.get("AOC_SESSION")
if inp.exists() and inp.stat().st_size > 0:
    print("input.txt already there")
elif session:
    req = urllib.request.Request(
        f"https://adventofcode.com/{YEAR}/day/{day}/input",
        headers={"Cookie": f"session={session}", "User-Agent": "personal aoc template script"},
    )
    try:
        inp.write_bytes(urllib.request.urlopen(req).read())
        print("downloaded input.txt")
    except Exception as e:
        print(f"could not download input ({e}) - paste it into {inp.relative_to(ROOT)}")
else:
    inp.touch()
    print(f"no AOC_SESSION in .env - paste your input into {inp.relative_to(ROOT)}")
